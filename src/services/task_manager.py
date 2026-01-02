import logging
from typing import List, Optional
from ..models.task import Task
from ..storage.base_storage import BaseStorage
from .reminder_service import ReminderService


class TaskManager:
    """
    Core business logic for task operations (create, update, delete, search, filter, sort).
    """

    def __init__(self, storage: BaseStorage):
        self.storage = storage
        self.reminder_service = ReminderService()
        self.logger = logging.getLogger(__name__)

    async def create_task(
        self,
        title: str,
        description: Optional[str] = None,
        priority: Optional[str] = None,
        tags: Optional[List[str]] = None,
        due_date: Optional[str] = None,
        recurrence_pattern: Optional[dict] = None
    ) -> Task:
        """Create a new task."""
        from datetime import datetime
        from ..models.recurrence_pattern import RecurrencePattern
        from ..models.recurrence_frequency import RecurrenceFrequency
        self.logger.info(f"Creating task: {title}")

        # Parse due_date string to datetime if provided
        parsed_due_date = None
        if due_date:
            try:
                parsed_due_date = datetime.fromisoformat(due_date.replace('Z', '+00:00'))
            except ValueError:
                self.logger.error(f"Invalid due_date format: {due_date}")
                raise ValueError(f"Invalid due_date format: {due_date}. Use ISO 8601 format.")

        # Create RecurrencePattern object if recurrence_pattern is provided
        recurrence_pattern_obj = None
        if recurrence_pattern:
            frequency = RecurrenceFrequency(recurrence_pattern.get('frequency', 'daily'))
            interval = recurrence_pattern.get('interval', 1)
            end_date = recurrence_pattern.get('end_date')
            occurrence_count = recurrence_pattern.get('occurrence_count')

            recurrence_pattern_obj = RecurrencePattern(
                frequency=frequency,
                interval=interval,
                end_date=end_date,
                occurrence_count=occurrence_count
            )

        task = Task(
            title=title,
            description=description,
            priority=priority,
            tags=tags or [],
            due_date=parsed_due_date,
            recurrence_pattern=recurrence_pattern_obj
        )
        created_task = await self.storage.create_task(task)
        self.logger.info(f"Task created with ID: {created_task.id}")

        # Schedule a reminder if a due date is provided
        if parsed_due_date:
            self.logger.info(f"Scheduling reminder for task {created_task.id} due on {parsed_due_date}")
            # Convert datetime to ISO string for the task object
            created_task.due_date = parsed_due_date.isoformat()
            await self.reminder_service.schedule_reminder(
                created_task,
                callback=self._on_reminder_triggered
            )

        return created_task

    def _on_reminder_triggered(self, task_id: str):
        """Callback when a reminder is triggered."""
        print(f"REMINDER: Task '{task_id}' is due soon!")
        # In a real implementation, this would send a notification to the user

    async def get_task(self, task_id: str) -> Optional[Task]:
        """Retrieve a task by ID."""
        return await self.storage.get_task(task_id)

    async def update_task(self, task_id: str, **kwargs) -> Optional[Task]:
        """Update an existing task."""
        self.logger.info(f"Updating task: {task_id}")
        task = await self.storage.get_task(task_id)
        if not task:
            self.logger.warning(f"Task not found for update: {task_id}")
            return None

        # Check if due_date is being updated
        new_due_date = kwargs.get('due_date')
        old_due_date = task.due_date

        # Update task fields based on provided kwargs
        for key, value in kwargs.items():
            if hasattr(task, key):
                if key == 'due_date' and value is not None:
                    # Parse the new due date
                    from datetime import datetime
                    try:
                        parsed_due_date = datetime.fromisoformat(value.replace('Z', '+00:00'))
                        setattr(task, key, parsed_due_date)
                    except ValueError:
                        self.logger.error(f"Invalid due_date format: {value}")
                        raise ValueError(f"Invalid due_date format: {value}. Use ISO 8601 format.")
                else:
                    setattr(task, key, value)

        updated_task = await self.storage.update_task(task_id, task)
        self.logger.info(f"Task updated: {task_id}")

        # If due date was updated, reschedule the reminder
        if new_due_date is not None and new_due_date != (old_due_date.isoformat() if old_due_date else None):
            self.logger.info(f"Rescheduling reminder for task: {task_id}")
            # Cancel the old reminder
            self.reminder_service.cancel_reminder(task_id)

            # Schedule a new reminder if the new due date is set
            if new_due_date:
                await self.reminder_service.schedule_reminder(
                    updated_task,
                    callback=self._on_reminder_triggered
                )

        return updated_task

    async def delete_task(self, task_id: str) -> bool:
        """Delete a task by ID."""
        self.logger.info(f"Deleting task: {task_id}")
        # Cancel any scheduled reminder for this task
        self.reminder_service.cancel_reminder(task_id)
        result = await self.storage.delete_task(task_id)
        if result:
            self.logger.info(f"Task deleted: {task_id}")
        else:
            self.logger.warning(f"Failed to delete task: {task_id} (not found)")
        return result

    async def list_tasks(
        self, 
        status: Optional[str] = None, 
        priority: Optional[str] = None, 
        tag: Optional[str] = None,
        search: Optional[str] = None
    ) -> List[Task]:
        """List tasks with optional filtering."""
        return await self.storage.list_tasks(status, priority, tag, search)

    async def mark_task_status(self, task_id: str, status: str) -> Optional[Task]:
        """Mark a task as complete or incomplete."""
        self.logger.info(f"Marking task {task_id} as {status}")
        task = await self.storage.get_task(task_id)
        if not task:
            self.logger.warning(f"Task not found for status update: {task_id}")
            return None

        if status == "completed":
            if task.recurrence_pattern:
                # If the task is recurring, handle it specially
                self.logger.info(f"Handling recurring task completion: {task_id}")
                # Cancel the reminder for the current task since it's being completed
                self.reminder_service.cancel_reminder(task_id)
                return await self.handle_completed_task(task_id)
            else:
                # Cancel the reminder for the task being completed
                self.logger.info(f"Marking task as completed: {task_id}")
                self.reminder_service.cancel_reminder(task_id)
                task.mark_complete()
        elif status == "active":
            self.logger.info(f"Marking task as active: {task_id}")
            task.mark_incomplete()
        else:
            self.logger.error(f"Invalid status for task {task_id}: {status}")
            raise ValueError("Status must be either 'completed' or 'active'")

        result = await self.storage.update_task(task_id, task)
        self.logger.info(f"Task status updated: {task_id}")
        return result

    # Methods for User Story 2 (Task Organization)
    async def search_tasks(self, query: str) -> List[Task]:
        """Search tasks by keyword in title or description."""
        self.logger.info(f"Searching tasks for query: {query}")
        results = await self.storage.list_tasks(search=query)
        self.logger.info(f"Found {len(results)} tasks matching query: {query}")
        return results

    async def filter_tasks(
        self,
        status: Optional[str] = None,
        priority: Optional[str] = None,
        tag: Optional[str] = None
    ) -> List[Task]:
        """Filter tasks by status, priority, or tag."""
        self.logger.info(f"Filtering tasks - status: {status}, priority: {priority}, tag: {tag}")
        results = await self.storage.list_tasks(status, priority, tag)
        self.logger.info(f"Found {len(results)} tasks after filtering")
        return results

    async def sort_tasks(self, tasks: List[Task], sort_by: str, order: str = "asc") -> List[Task]:
        """Sort tasks by various criteria."""
        self.logger.info(f"Sorting {len(tasks)} tasks by {sort_by} in {order} order")
        reverse = order == "desc"

        if sort_by == "title":
            sorted_tasks = sorted(tasks, key=lambda t: t.title, reverse=reverse)
        elif sort_by == "due_date":
            sorted_tasks = sorted(tasks, key=lambda t: t.due_date or t.created_at, reverse=reverse)
        elif sort_by == "priority":
            # Define priority order for sorting
            priority_order = {"high": 3, "medium": 2, "low": 1}
            sorted_tasks = sorted(tasks, key=lambda t: priority_order.get(t.priority, 0) if t.priority else 0, reverse=reverse)
        elif sort_by == "created_at":
            sorted_tasks = sorted(tasks, key=lambda t: t.created_at, reverse=reverse)
        elif sort_by == "completed_at":
            sorted_tasks = sorted(tasks, key=lambda t: t.completed_at or t.created_at, reverse=reverse)
        else:
            # Default to sorting by creation date
            sorted_tasks = sorted(tasks, key=lambda t: t.created_at, reverse=reverse)

        self.logger.info(f"Tasks sorted successfully by {sort_by}")
        return sorted_tasks

    # Additional methods for User Story 2 (Task Organization)
    async def assign_priority(self, task_id: str, priority: str) -> Optional[Task]:
        """Assign priority to a task."""
        self.logger.info(f"Assigning priority '{priority}' to task: {task_id}")
        task = await self.storage.get_task(task_id)
        if not task:
            self.logger.warning(f"Task not found for priority assignment: {task_id}")
            return None

        task.priority = priority
        result = await self.storage.update_task(task_id, task)
        self.logger.info(f"Priority assigned to task: {task_id}")
        return result

    async def add_tags(self, task_id: str, tags: List[str]) -> Optional[Task]:
        """Add tags to a task."""
        self.logger.info(f"Adding tags {tags} to task: {task_id}")
        task = await self.storage.get_task(task_id)
        if not task:
            self.logger.warning(f"Task not found for tag assignment: {task_id}")
            return None

        # Add new tags without duplicates
        for tag in tags:
            if tag not in task.tags:
                task.tags.append(tag)

        result = await self.storage.update_task(task_id, task)
        self.logger.info(f"Tags added to task: {task_id}")
        return result

    # Methods for User Story 3 (Intelligent Task Management)
    async def handle_completed_task(self, task_id: str) -> Optional[Task]:
        """Handle a completed task, creating a new instance if it's recurring."""
        self.logger.info(f"Handling completed recurring task: {task_id}")
        from .recurring_task_service import RecurringTaskService

        recurring_service = RecurringTaskService(self.storage)
        completed_task = await self.storage.get_task(task_id)

        if not completed_task:
            self.logger.warning(f"Task not found for completion handling: {task_id}")
            return None

        # Mark the task as completed
        completed_task.status = "completed"
        from datetime import datetime
        completed_task.completed_at = datetime.now()

        # Update the task in storage
        updated_task = await self.storage.update_task(task_id, completed_task)
        self.logger.info(f"Original recurring task marked as completed: {task_id}")

        # If the task is recurring, generate the next instance
        if completed_task.recurrence_pattern:
            self.logger.info(f"Generating next instance for recurring task: {task_id}")
            next_instance = await recurring_service.handle_completed_recurring_task(task_id)
            if next_instance:
                self.logger.info(f"New instance created for recurring task: {next_instance.id}")
                # Schedule a reminder for the new instance if it has a due date
                if next_instance.due_date:
                    self.logger.info(f"Scheduling reminder for new instance: {next_instance.id}")
                    await self.reminder_service.schedule_reminder(
                        next_instance,
                        callback=self._on_reminder_triggered
                    )
            return next_instance  # Return the new instance if created

        return updated_task
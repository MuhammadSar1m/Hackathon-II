from datetime import datetime, timedelta
from typing import List, Optional
from ..models.task import Task, RecurrencePattern
from ..storage.base_storage import BaseStorage


class RecurringTaskService:
    """
    Service for handling recurring tasks.
    """
    
    def __init__(self, storage: BaseStorage):
        self.storage = storage

    async def create_recurring_task(self, task: Task) -> Task:
        """
        Create a recurring task.
        """
        if not task.recurrence_pattern:
            raise ValueError("Task must have a recurrence pattern to be recurring")

        return await self.storage.create_task(task)

    async def generate_next_instance(self, task_id: str) -> Optional[Task]:
        """
        Generate the next instance of a recurring task based on its recurrence pattern.
        """
        original_task = await self.storage.get_task(task_id)
        if not original_task or not original_task.recurrence_pattern:
            return None

        # Create a new task based on the original but with updated dates
        next_task = Task(
            title=original_task.title,
            description=original_task.description,
            priority=original_task.priority,
            tags=original_task.tags[:],  # Copy the tags list
            due_date=original_task.due_date,
            recurrence_pattern=original_task.recurrence_pattern
        )

        # Calculate the next due date based on the recurrence pattern
        if original_task.due_date:
            next_task.due_date = self._calculate_next_date(
                original_task.due_date,
                original_task.recurrence_pattern
            )

        # Save the new instance
        return await self.storage.create_task(next_task)

    def _calculate_next_date(self, current_date: datetime, pattern: RecurrencePattern) -> datetime:
        """
        Calculate the next date based on the recurrence pattern.
        """
        if pattern.frequency == "daily":
            return current_date + timedelta(days=pattern.interval)
        elif pattern.frequency == "weekly":
            return current_date + timedelta(weeks=pattern.interval)
        elif pattern.frequency == "monthly":
            # For simplicity, we'll add the interval in months
            # In a real implementation, we'd need to handle month boundaries properly
            import calendar
            current_year = current_date.year
            current_month = current_date.month + pattern.interval
            while current_month > 12:
                current_year += 1
                current_month -= 12
            # Get the number of days in the target month
            max_day = calendar.monthrange(current_year, current_month)[1]
            # Use the minimum of the current day and max day to avoid invalid dates
            new_day = min(current_date.day, max_day)
            return current_date.replace(year=current_year, month=current_month, day=new_day)
        elif pattern.frequency == "yearly":
            return current_date.replace(year=current_date.year + pattern.interval)
        else:
            # Default to the same date if frequency is unknown
            return current_date

    async def get_recurring_instances(self, task_id: str, from_date: Optional[datetime] = None, to_date: Optional[datetime] = None) -> List[Task]:
        """
        Get all instances of a recurring task within a date range.
        """
        # This is a simplified implementation
        # In a real system, we would generate instances on-demand or store them
        original_task = await self.storage.get_task(task_id)
        if not original_task or not original_task.recurrence_pattern:
            return []

        # For now, just return the original task if it falls within the date range
        instances = []
        if original_task.due_date:
            if (not from_date or original_task.due_date >= from_date) and \
               (not to_date or original_task.due_date <= to_date):
                instances.append(original_task)

        return instances

    async def handle_completed_recurring_task(self, task_id: str) -> Optional[Task]:
        """
        Handle a completed recurring task by generating the next instance if needed.
        """
        completed_task = await self.storage.get_task(task_id)
        if not completed_task or not completed_task.recurrence_pattern:
            return None

        # Check if the task should generate a new instance
        should_generate = True

        # Check if there's an end date
        if completed_task.recurrence_pattern.end_date:
            if datetime.now() >= completed_task.recurrence_pattern.end_date:
                should_generate = False

        # Check if there's a maximum occurrence count
        if completed_task.recurrence_pattern.occurrence_count:
            # In a real implementation, we would track how many instances have been created
            # For now, we'll assume we can continue generating instances
            pass

        if should_generate:
            return await self.generate_next_instance(task_id)

        return None
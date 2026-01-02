import asyncio
from datetime import datetime, timedelta
from typing import Callable, Dict, List
from uuid import UUID
from ..models.task import Task


class ReminderService:
    """
    Service for handling task reminders.
    """
    
    def __init__(self):
        self.reminders: Dict[UUID, List[Callable]] = {}  # Maps task_id to reminder callbacks
        self.scheduled_tasks: Dict[UUID, asyncio.Task] = {}  # Maps task_id to scheduled asyncio tasks

    async def schedule_reminder(self, task: Task, callback: Callable[[Task], None] = None) -> bool:
        """
        Schedule a reminder for a task based on its due date.
        """
        if not task.due_date:
            return False

        # Calculate time until reminder (default to 15 minutes before due date)
        from datetime import datetime
        from ..config import Config
        # Parse the due date string to datetime object
        due_datetime = datetime.fromisoformat(task.due_date.replace('Z', '+00:00'))
        reminder_time = due_datetime - timedelta(minutes=Config.DEFAULT_REMINDER_TIME)
        time_until_reminder = reminder_time - datetime.now()

        if time_until_reminder.total_seconds() <= 0:
            # If the reminder time has already passed, trigger immediately
            if callback:
                callback(task)
            return True

        # Schedule the reminder
        task_id = task.id
        scheduled_task = asyncio.create_task(
            self._wait_and_trigger_reminder(task_id, time_until_reminder, callback)
        )
        self.scheduled_tasks[task_id] = scheduled_task

        return True

    async def _wait_and_trigger_reminder(self, task_id: UUID, delay: timedelta, callback: Callable[[Task], None]):
        """
        Internal method to wait for the reminder time and trigger the callback.
        """
        await asyncio.sleep(delay.total_seconds())
        
        # Remove from scheduled tasks when done
        if task_id in self.scheduled_tasks:
            del self.scheduled_tasks[task_id]
        
        # Trigger the callback
        if callback:
            callback(task_id)

    def cancel_reminder(self, task_id: UUID) -> bool:
        """
        Cancel a scheduled reminder for a task.
        """
        if task_id in self.scheduled_tasks:
            task = self.scheduled_tasks[task_id]
            task.cancel()
            del self.scheduled_tasks[task_id]
            return True
        return False

    def get_scheduled_reminders_count(self) -> int:
        """
        Get the count of currently scheduled reminders.
        """
        return len(self.scheduled_tasks)

    async def schedule_reminders_for_tasks(self, tasks: List[Task], callback: Callable[[Task], None] = None):
        """
        Schedule reminders for multiple tasks.
        """
        for task in tasks:
            await self.schedule_reminder(task, callback)
from datetime import datetime
from typing import List, Optional
from uuid import uuid4
from .task_status import TaskStatus
from .priority import Priority
from .recurrence_pattern import RecurrencePattern


class Task:
    """
    The core entity representing a todo item with properties that support all three levels of complexity.
    """
    def __init__(self, title: str, description: str = None, status: TaskStatus = TaskStatus.ACTIVE,
                 priority: str = None, tags: List[str] = None, due_date: str = None,
                 created_at: str = None, completed_at: str = None, recurrence_pattern: RecurrencePattern = None, id: str = None):
        self.id = id if id is not None else str(uuid4())
        self.title = title
        self.description = description
        self.status = status
        self.priority = priority
        self.tags = tags if tags is not None else []
        self.due_date = due_date
        self.created_at = created_at if created_at is not None else datetime.now().isoformat()
        self.completed_at = completed_at
        # Handle both dict and RecurrencePattern objects for recurrence_pattern
        if isinstance(recurrence_pattern, dict):
            # Create a RecurrencePattern object from the dict
            self.recurrence_pattern = RecurrencePattern(
                frequency=recurrence_pattern.get('frequency'),
                interval=recurrence_pattern.get('interval', 1),
                end_date=recurrence_pattern.get('end_date'),
                occurrence_count=recurrence_pattern.get('occurrence_count')
            )
        else:
            self.recurrence_pattern = recurrence_pattern

    def mark_complete(self):
        """Mark the task as complete and update the completed_at timestamp."""
        self.status = TaskStatus.COMPLETED
        self.completed_at = datetime.now().isoformat()

    def mark_incomplete(self):
        """Mark the task as incomplete and clear the completed_at timestamp."""
        self.status = TaskStatus.ACTIVE
        self.completed_at = None

    def validate_title(self):
        """Validate that the title is not empty."""
        if not self.title or not self.title.strip():
            raise ValueError('Title must not be empty')

    def validate_due_date(self):
        """Validate that the due date is in the future."""
        if self.due_date:
            from datetime import datetime
            try:
                due_datetime = datetime.fromisoformat(self.due_date.replace('Z', '+00:00'))
                if due_datetime < datetime.now():
                    raise ValueError('Due date must be in the future')
            except ValueError:
                raise ValueError('Invalid due date format')
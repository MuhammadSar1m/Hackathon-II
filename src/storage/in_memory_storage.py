from typing import Dict, List, Optional
from .base_storage import BaseStorage
from ..models.task import Task


class InMemoryStorage(BaseStorage):
    """
    In-memory storage implementation for Phase I.
    """

    def __init__(self):
        self._tasks: Dict[str, Task] = {}

    async def create_task(self, task: Task) -> Task:
        """Create a new task."""
        self._tasks[task.id] = task
        return task

    async def get_task(self, task_id: str) -> Optional[Task]:
        """Retrieve a task by ID."""
        return self._tasks.get(task_id)

    async def update_task(self, task_id: str, task: Task) -> Optional[Task]:
        """Update an existing task."""
        if task_id in self._tasks:
            self._tasks[task_id] = task
            return task
        return None

    async def delete_task(self, task_id: str) -> bool:
        """Delete a task by ID."""
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False

    async def list_tasks(
        self,
        status: Optional[str] = None,
        priority: Optional[str] = None,
        tag: Optional[str] = None,
        search: Optional[str] = None
    ) -> List[Task]:
        """List tasks with optional filtering."""
        tasks = list(self._tasks.values())

        if status:
            tasks = [task for task in tasks if task.status == status]

        if priority:
            tasks = [task for task in tasks if task.priority and task.priority == priority]

        if tag:
            tasks = [task for task in tasks if tag in task.tags]

        if search:
            search_lower = search.lower()
            tasks = [
                task for task in tasks
                if search_lower in task.title.lower() or
                (task.description and search_lower in task.description.lower())
            ]

        return tasks
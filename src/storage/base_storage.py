from abc import ABC, abstractmethod
from typing import List, Optional
from ..models.task import Task


class BaseStorage(ABC):
    """
    Abstract base class for storage implementations.
    """

    @abstractmethod
    async def create_task(self, task: Task) -> Task:
        """Create a new task."""
        pass

    @abstractmethod
    async def get_task(self, task_id: str) -> Optional[Task]:
        """Retrieve a task by ID."""
        pass

    @abstractmethod
    async def update_task(self, task_id: str, task: Task) -> Optional[Task]:
        """Update an existing task."""
        pass

    @abstractmethod
    async def delete_task(self, task_id: str) -> bool:
        """Delete a task by ID."""
        pass

    @abstractmethod
    async def list_tasks(
        self,
        status: Optional[str] = None,
        priority: Optional[str] = None,
        tag: Optional[str] = None,
        search: Optional[str] = None
    ) -> List[Task]:
        """List tasks with optional filtering."""
        pass
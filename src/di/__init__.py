from typing import Type, TypeVar
from .storage.base_storage import BaseStorage
from .storage.in_memory_storage import InMemoryStorage
from .storage.database_storage import DatabaseStorage
from .services.task_manager import TaskManager
from .services.recurring_task_service import RecurringTaskService
from .services.reminder_service import ReminderService
from .controllers.task_controller import TaskController
from .config import Config


T = TypeVar('T')


class DependencyContainer:
    """
    Simple dependency injection container for the Todo Application.
    """

    def __init__(self):
        self._services = {}
        self._config = Config()
        self._initialize_services()

    def _initialize_services(self):
        """
        Initialize services based on configuration.
        """
        # Initialize storage based on configuration
        if self._config.STORAGE_TYPE == "database":
            storage = DatabaseStorage(self._config.DATABASE_URL)
        else:
            # Default to in-memory storage
            storage = InMemoryStorage()

        self._services[BaseStorage] = storage

        # Initialize services
        self._services[ReminderService] = ReminderService()
        self._services[RecurringTaskService] = RecurringTaskService(storage)
        self._services[TaskManager] = TaskManager(storage)

        # Initialize controllers
        task_manager = self._services[TaskManager]
        self._services[TaskController] = TaskController(task_manager)

    def get(self, service_type: Type[T]) -> T:
        """
        Get an instance of the requested service type.
        """
        if service_type in self._services:
            return self._services[service_type]

        raise ValueError(f"Service of type {service_type} not registered in container")

    def register(self, service_type: Type[T], instance: T):
        """
        Register a service instance.
        """
        self._services[service_type] = instance


# Global dependency container instance
container = DependencyContainer()
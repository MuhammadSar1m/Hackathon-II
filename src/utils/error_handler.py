from typing import Optional


class TodoAppError(Exception):
    """
    Base exception class for the Todo Application.
    """
    def __init__(self, message: str, error_code: Optional[str] = None):
        self.message = message
        self.error_code = error_code
        super().__init__(self.message)


class TaskNotFoundError(TodoAppError):
    """
    Exception raised when a task is not found.
    """
    def __init__(self, task_id: str):
        super().__init__(f"Task with ID {task_id} not found", "TASK_NOT_FOUND")


class ValidationError(TodoAppError):
    """
    Exception raised when validation fails.
    """
    def __init__(self, message: str):
        super().__init__(message, "VALIDATION_ERROR")


class StorageError(TodoAppError):
    """
    Exception raised when storage operations fail.
    """
    def __init__(self, message: str):
        super().__init__(message, "STORAGE_ERROR")
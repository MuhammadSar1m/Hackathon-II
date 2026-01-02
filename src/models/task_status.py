from enum import Enum


class TaskStatus(str, Enum):
    """
    Enumeration for task status values.
    """
    ACTIVE = "active"
    COMPLETED = "completed"
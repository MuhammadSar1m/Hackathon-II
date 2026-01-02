from enum import Enum


class Priority(str, Enum):
    """
    Enumeration for task priority levels.
    """
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
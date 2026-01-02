from enum import Enum


class RecurrenceFrequency(str, Enum):
    """
    Enumeration for recurrence frequency values.
    """
    DAILY = "daily"
    WEEKLY = "weekly"
    MONTHLY = "monthly"
    YEARLY = "yearly"
from datetime import datetime
from typing import Optional
from pydantic import BaseModel
from .recurrence_frequency import RecurrenceFrequency


class RecurrencePattern:
    """
    Configuration for recurring tasks.
    """
    def __init__(self, frequency: RecurrenceFrequency, interval: int = 1, end_date: str = None, occurrence_count: int = None):
        self.frequency = frequency
        self.interval = interval
        self.end_date = end_date
        self.occurrence_count = occurrence_count
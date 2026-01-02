class Config:
    """
    Configuration settings for the Todo Application.
    """
    # Default reminder time in minutes before due date
    DEFAULT_REMINDER_TIME = 15
    
    # Storage type: 'in_memory' or 'database'
    STORAGE_TYPE = 'in_memory'
    
    # Log level: 'DEBUG', 'INFO', 'WARNING', 'ERROR'
    LOG_LEVEL = 'INFO'
    
    # Maximum number of tasks to store (for performance)
    MAX_TASKS = 10000
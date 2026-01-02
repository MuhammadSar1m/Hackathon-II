from typing import Any
from uuid import UUID


def validate_uuid(uuid_string: str) -> bool:
    """
    Validate if the given string is a valid UUID.
    """
    try:
        UUID(uuid_string)
        return True
    except ValueError:
        return False


def validate_task_data(data: dict) -> dict:
    """
    Validate task data and return any errors.
    """
    errors = []
    
    # Validate title
    if 'title' not in data or not data['title'] or not data['title'].strip():
        errors.append("Title is required and cannot be empty")
    
    # Validate status if provided
    if 'status' in data and data['status'] not in ['active', 'completed']:
        errors.append("Status must be either 'active' or 'completed'")
    
    # Validate priority if provided
    if 'priority' in data and data['priority'] not in ['low', 'medium', 'high']:
        errors.append("Priority must be 'low', 'medium', or 'high'")
    
    # Validate due date format if provided (simplified)
    if 'due_date' in data and data['due_date']:
        # In a real implementation, we would validate the date format
        pass
    
    return {"valid": len(errors) == 0, "errors": errors}


def validate_recurrence_pattern(pattern: dict) -> dict:
    """
    Validate recurrence pattern data and return any errors.
    """
    errors = []
    
    if not isinstance(pattern, dict):
        errors.append("Recurrence pattern must be a dictionary")
        return {"valid": False, "errors": errors}
    
    # Validate frequency
    if 'frequency' not in pattern or pattern['frequency'] not in ['daily', 'weekly', 'monthly', 'yearly']:
        errors.append("Frequency must be 'daily', 'weekly', 'monthly', or 'yearly'")
    
    # Validate interval
    if 'interval' in pattern:
        try:
            interval = int(pattern['interval'])
            if interval < 1:
                errors.append("Interval must be a positive integer")
        except (ValueError, TypeError):
            errors.append("Interval must be a positive integer")
    
    return {"valid": len(errors) == 0, "errors": errors}
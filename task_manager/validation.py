from datetime import datetime

def validate_task_title(title):
    if not title or title.strip() == "":
        raise ValueError("Title cannot be empty")
    if len(title) > 100:
        raise ValueError("Title cannot exceed 100 characters")
    return title.strip()

def validate_task_description(description):
    if not description or description.strip() == "":
        raise ValueError("Description cannot be empty")
    if len(description) > 500:
        raise ValueError("Description cannot exceed 500 characters")
    return description.strip()

def validate_due_date(due_date):
    if not due_date or due_date.strip() == "":
        raise ValueError("Due date cannot be empty")
    
    try:
        parsed_date = datetime.strptime(due_date.strip(), "%Y-%m-%d")
        today = datetime.now().date()
        
        if parsed_date.date() < today:
            raise ValueError("Due date cannot be in the past")
        
        return due_date.strip()
    except ValueError:
        raise ValueError("Invalid date format. Please use YYYY-MM-DD format")
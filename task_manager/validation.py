from datetime import datetime


def validate_task_title(title):
    if len(title.strip()) < 3:
        raise ValueError("Task title must be at least 3 characters long.")
    return True


def validate_task_description(description):
    if len(description.strip()) < 5:
        raise ValueError("Task description must be at least 5 characters long.")
    return True


def validate_due_date(due_date):
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
        return True
    except ValueError:
        raise ValueError("Due date must be in YYYY-MM-DD format.")

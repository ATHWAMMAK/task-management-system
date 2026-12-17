from datetime import datetime


def validate_task_title(title):
    return len(title.strip()) >= 3


def validate_task_description(description):
    return len(description.strip()) >= 5


def validate_due_date(due_date):
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
        return True
    except ValueError:
        return False
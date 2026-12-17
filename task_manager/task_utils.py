from .validation import (
    validate_due_date,
    validate_task_description,
    validate_task_title,
)

tasks = []


def add_task(title, description, due_date):
    if not validate_task_title(title):
        print("Error: invalid task title.")
        return False

    if not validate_task_description(description):
        print("Error: invalid task description.")
        return False

    if not validate_due_date(due_date):
        print("Error: invalid due date.")
        return False

    task = {
        "title": title,
        "description": description,
        "due_date": due_date,
        "completed": False,
    }

    tasks.append(task)
    print(f"Task '{title}' added.")
    return True

def mark_task_as_complete(index, tasks=tasks):
    if 0 <= index < len(tasks):
        tasks[index]["completed"] = True
        print("Task marked as complete!")
    else:
        print("Invalid task index")

def view_pending_tasks(tasks=tasks):
    pending_found = False

    for index, task in enumerate(tasks):
        if not task["completed"]:
            print(f"{index}: {task['title']} - {task['description']} (Due: {task['due_date']})")
            pending_found = True

    if not pending_found:
        print("No pending tasks.")

def calculate_progress(tasks=tasks):
    if len(tasks) == 0:
        return 0

    completed_tasks = 0

    for task in tasks:
        if task["completed"]:
            completed_tasks += 1

    total_tasks = len(tasks)
    progress = (completed_tasks / total_tasks) * 100

    return progress
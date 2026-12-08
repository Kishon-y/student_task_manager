
import json
import os

FILE_PATH = "data/tasks.json"


def load_tasks():
    """Load tasks from the JSON file."""
    if not os.path.exists(FILE_PATH):
        return []

    with open(FILE_PATH, "r") as file:
        content = file.read().strip()

        if not content:
            return []

        return json.loads(content)


def add_task(title):
    """Add a new task."""
    tasks = load_tasks()

    task = {
        "id": len(tasks) + 1,
        "title": title,
        "completed": False
    }

    tasks.append(task)

    with open(FILE_PATH, "w") as file:
        json.dump(tasks, file, indent=4)

    return task


def view_tasks():
    """Display all available tasks."""
    tasks = load_tasks()

    if not tasks:
        return "No tasks found!"

    output = "\n===== YOUR TASKS =====\n"

    for task in tasks:
        status = "Completed" if task["completed"] else "Pending"

        output += (
            f"\nID: {task['id']}"
            f"\nTask: {task['title']}"
            f"\nStatus: {status}\n"
        )

    return output

def complete_task(task_id):
    """Mark a task as completed."""
    tasks = load_tasks()

    for task in tasks:
        if task["id"] == task_id:

            if task["completed"]:
                return "Task is already completed!"

            task["completed"] = True

            with open(FILE_PATH, "w") as file:
                json.dump(tasks, file, indent=4)

            return f"Task {task_id} marked as completed!"

    return f"Task with ID {task_id} not found!"

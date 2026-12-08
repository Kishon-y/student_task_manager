import json
import os

FILE_PATH = "data/tasks.json"


def load_tasks():
    if not os.path.exists(FILE_PATH):
        return []

    with open(FILE_PATH, "r") as file:
        return json.load(file)


def add_task(title):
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
tasks = [
    {"id": 1, "title": "Learn FastAPI", "completed": False},
    {"id": 2, "title": "Learn Git", "completed": True}
]


def get_all_tasks():
    return tasks


def create_task(task_data):
    new_id = len(tasks) + 1

    new_task = {
        "id": new_id,
        "title": task_data.title,
        "completed": task_data.completed
    }

    tasks.append(new_task)

    return new_task


def update_task(task_id, task_data):
    for task in tasks:
        if task["id"] == task_id:
            task["title"] = task_data.title
            task["completed"] = task_data.completed

            return task

    return None

def delete_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            return task

    return None
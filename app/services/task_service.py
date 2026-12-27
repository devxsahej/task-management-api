from app.repositories import task_repository


def get_tasks():
    return task_repository.get_all_tasks()


def create_task(task_data):
    return task_repository.create_task(task_data)
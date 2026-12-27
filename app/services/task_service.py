from app.repositories import task_repository


def get_tasks():
    return task_repository.get_all_tasks()


def create_task(task_data):
    return task_repository.create_task(task_data)

def update_task(task_id, task_data):
    return task_repository.update_task(task_id, task_data)

def delete_task(task_id):
    return task_repository.delete_task(task_id)
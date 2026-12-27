from app.services import task_service


def get_all_tasks():
    return task_service.get_tasks()


def create_task(task_data):
    return task_service.create_task(task_data)


def update_task(task_id, task_data):
    return task_service.update_task(task_id, task_data)


def delete_task(task_id):
    return task_service.delete_task(task_id)
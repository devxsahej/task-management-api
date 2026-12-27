from fastapi import APIRouter
from app.controllers import task_controller

router = APIRouter()

@router.get("/tasks")
def get_tasks():
    return task_controller.get_all_tasks()

from app.schemas.task_schema import TaskCreate

@router.post("/tasks")
def create_task(task_data: TaskCreate):
    return task_controller.create_task(task_data)


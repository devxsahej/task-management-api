from fastapi import FastAPI
from app.routers import task_routes

app = FastAPI()

app.include_router(task_routes.router)

@app.get("/")
def home():
    return {"message": "Task Management API is running"}
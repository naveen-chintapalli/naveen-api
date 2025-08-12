from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI()

# store tasks
tasks = []
task_counter = 1

# Pydantic models
class Task(BaseModel):
    id: int
    title: str
    completed: bool = False

class TaskCreate(BaseModel):
    title: str

class TaskUpdate(BaseModel):
    completed: bool

# Add 
@app.post("/tasks", response_model=Task)
def add_task(task_data: TaskCreate):
    global task_counter
    new_task = Task(id=task_counter, title=task_data.title, completed=False)
    tasks.append(new_task)
    task_counter += 1
    return new_task

# Get all tasks
@app.get("/tasks", response_model=List[Task])
def get_all_tasks():
    return tasks

# Update 
@app.put("/tasks/{task_id}", response_model=Task)
def update_task(task_id: int, update_data: TaskUpdate):
    for task in tasks:
        if task.id == task_id:
            task.completed = update_data.completed
            return task
    raise HTTPException(status_code=404, detail="Task not found")

# Delete 
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    for index, task in enumerate(tasks):
        if task.id == task_id:
            tasks.pop(index)
            return {"message": "Task deleted successfully"}
    raise HTTPException(status_code=404, detail="Task not found")

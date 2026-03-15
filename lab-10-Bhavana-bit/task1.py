from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict, List
import uuid

# Initialize FastAPI application
app = FastAPI()

# Define Pydantic models
class TodoRequest(BaseModel):
    """Request model for creating new todos"""
    name: str
    activity: str
    completed: bool = False

class TodoResponse(BaseModel):
    """Response model for todo items"""
    id: str
    name: str
    activity: str
    completed: bool

class TodoUpdate(BaseModel):
    """Update model for updating todo status"""
    task_id: str
    completed: bool

class TodoDelete(BaseModel):
    """Delete model for deleting a task"""
    task_id: str

# In-memory storage for todos
todos_db: Dict[str, TodoResponse] = {}

@app.get("/get-completed", response_model=List[TodoResponse])
async def get_completed_tasks():
    """Get all completed tasks"""
    return [todo for todo in todos_db.values() if todo.completed]

@app.get("/get-uncompleted", response_model=List[TodoResponse])
async def get_uncompleted_tasks():
    """Get all uncompleted tasks"""
    return [todo for todo in todos_db.values() if not todo.completed]

@app.post("/add-new", response_model=TodoResponse)
async def add_new_task(todo: TodoRequest):
    """Add a new task"""
    todo_id = str(uuid.uuid4())
    new_task = TodoResponse(
        id=todo_id,
        name=todo.name,
        activity=todo.activity,
        completed=todo.completed
    )
    todos_db[todo_id] = new_task
    return new_task

@app.put("/update-task")
async def update_task(todo: TodoUpdate):
    """Update task status"""
    task_id = todo.task_id
    if task_id not in todos_db:
        raise HTTPException(status_code=404, detail="Task not found")
    
    todos_db[task_id].completed = todo.completed
    return {"message": "Task updated successfully", "task": todos_db[task_id].model_dump()}

@app.delete("/delete-task")
async def delete_task(todo: TodoDelete):
    """Delete a task"""
    task_id = todo.task_id
    if task_id not in todos_db:
        raise HTTPException(status_code=404, detail="Task not found")
    
    del todos_db[task_id]
    return {"message": "Task deleted successfully"}

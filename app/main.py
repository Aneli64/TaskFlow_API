from fastapi import FastAPI, HTTPException, Depends
from app.schemas.task import TaskCreate, TaskUpdate, TaskPartialUpdate
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.models.task import Task

app = FastAPI(
    title="TaskFlow API",
    description="API for task management",
    version="0.1.0",    
)

@app.get("/")
def root():
    return {"message": "Welcome to TaskFlow API"}

# Create and get database session 
@app.get("/tasks")
def get_tasks(db: Session = Depends(get_db)):
    # Select from tasks
    tasks = db.query(Task).all()
    return tasks

# Create a new task and add to database
@app.post("/tasks")
def create_task(task: TaskCreate, db: Session = Depends(get_db)):
    new_task = Task(
        title=task.title,
        description=task.description,
        completed=task.completed
    )

    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return new_task

# Get inf about a exist task with id
@app.get("/tasks/{task_id}")
def get_task(task_id: int, db: Session = Depends(get_db)):
    task = db.query(Task).filter(Task.id == task_id).first()

    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")

    return task

# Update full task if id exists
@app.put("/tasks/{task_id}")
def update_task(
    task_id: int,
    updated_task: TaskUpdate,
    db: Session = Depends(get_db)
):
    task = db.query(Task).filter(Task.id == task_id).first()

    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")

    task.title = updated_task.title
    task.description = updated_task.description
    task.completed = updated_task.completed

    db.commit()
    db.refresh(task)

    return task

# Update partial task if id exists
@app.patch("/tasks/{task_id}")
def partial_update_task(
    task_id: int,
    updated_task: TaskPartialUpdate,
    db: Session = Depends(get_db)
):
    task = db.query(Task).filter(Task.id == task_id).first()

    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")

    if updated_task.title is not None:
        task.title = updated_task.title

    if updated_task.description is not None:
        task.description = updated_task.description

    if updated_task.completed is not None:
        task.completed = updated_task.completed

    db.commit()
    db.refresh(task)

    return task
# Delete task if id exist
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int, db: Session = Depends(get_db)):
    task = db.query(Task).filter(Task.id == task_id).first()

    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")

    db.delete(task)
    db.commit()

    return {"message": "Task deleted successfully"}
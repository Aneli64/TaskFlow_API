from fastapi import FastAPI, HTTPException
from app.schemas.task import TaskCreate, TaskUpdate, TaskPartialUpdate

app = FastAPI(
    title="TaskFlow API",
    description="API for task management",
    version="0.1.0",    
)

tasks = [
    {
        "id": 1,
        "title": "Learn FastAPI",
        "description": "Understand how endpoints work",
        "completed": False
    },
    {
        "id": 2,
        "title": "Learn PostgreSQL",
        "description": "Understand relational databases",
        "completed": False
    },
    {
        "id": 3,
        "title": "Learn IA",
        "description": "Understand IA",
        "completed": True
    }

]

@app.get("/")
def root():
    return {"message": "Welcome to TaskFlow API"}

# Show task in our dictionary
@app.get("/tasks")
def get_tasks():
    return tasks

# Create a new task with a pydantic structure
@app.post("/tasks")
def create_task(task: TaskCreate):
    new_task = {
        "id": len(tasks) + 1,
        "title": task.title,
        "description": task.description,
        "completed": task.completed
    }

    tasks.append(new_task)

    return new_task

# Get task if id exist in our dictionary of tasks
@app.get("/tasks/{task_id}")
def get_task(task_id: int):

    for task in tasks:
        if task["id"] == task_id:
            return task

    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )

# Update full task if id exist
@app.put("/tasks/{task_id}")
def update_task(task_id: int, updated_task: TaskUpdate):

    for task in tasks:
        if task["id"] == task_id:
            task["title"] = updated_task.title
            task["description"] = updated_task.description
            task["completed"] = updated_task.completed
            return task

    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )

# Update partial task if id exist
@app.patch("/tasks/{task_id}")
def partial_update_task(task_id: int, updated_task: TaskPartialUpdate):

    for task in tasks:
        if task["id"] == task_id:
            # Convert pydantic table of taskPartialUpdate in a python dictionary
            # with exclude_unset=True exclude fields that were not entered
            update_data = updated_task.model_dump(exclude_unset=True)

            for key, value in update_data.items():
                task[key] = value

            return task

    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )

# Delete task if id exist
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            return {"message": "Task deleted successfully"}

    raise HTTPException(status_code=404, detail="Task not found")
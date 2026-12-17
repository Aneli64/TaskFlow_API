from pydantic import BaseModel

# Create task structure
class TaskCreate(BaseModel):
    title: str
    description: str = ""
    completed: bool = False

# Update task structure
class TaskUpdate(BaseModel):
    title: str
    description: str
    completed: bool

# Update partial task structure
class TaskPartialUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    completed: bool | None = None
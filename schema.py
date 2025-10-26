
from pydantic import BaseModel, Field

class TaskBase(BaseModel):
    name: str
    description: str | None = Field(None, max_length=1000)
    status: str
class Task(TaskBase):
    id: int
    class Config:
        from_attributes = True
class TaskCreate(TaskBase):
    pass
class TaskUpdate(TaskBase):
    name: str | None
    description: str | None
    status: str | None
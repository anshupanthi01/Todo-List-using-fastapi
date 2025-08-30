from pydantic import BaseModel

class TodoBase(BaseModel):
    title: str
    description: str = ""
    completed: bool = False

class TodoCreate(TodoBase):
    pass

class TodoUpdate(BaseModel):
    completed: bool

class Todo(TodoBase):
    id: int

    class Config:
        orm_mode = True

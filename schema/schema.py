from typing import List
from pydantic import BaseModel

class TaskCreate(BaseModel):
    task: str
    description: str

class TaskResponse(BaseModel):
    id: int
    task: str
    description: str
    done: bool

    model_config = {"from_attributes": True}

class UserCreate(BaseModel):
    username: str
    email: str
    password: str

class UserRead(BaseModel):
    id: int
    username: str
    email: str
    tasks: List[TaskResponse]

    model_config = {"from_attributes": True}





class TokenData(BaseModel):
    email: str | None = None


class TaskUpdateResponse(BaseModel):
    id: int
    task : str
    done : bool

    model_config = {"from_attributes": True}

class LoginRequest(BaseModel):
    email: str
    password: str
from datetime import datetime
from typing import Literal, Optional
from pydantic import BaseModel, Field


class CreateTask(BaseModel):
    task_id : int
    task_name : str
    description : str = Field(default=None, max_length=180, min_length=10)
    status : Literal["True", "False"] = "False"
    created_at : Optional[datetime] = datetime.utcnow
    updated_at : Optional[datetime] = None

class UpdateTask(BaseModel):
    task_name : Optional[str]
    description : Optional[str] = Field(default=None, max_length=180, min_length=10)
    status : Optional[Literal["True", "False"]] = "False"
    updated_at : Optional[datetime] = datetime.utcnow


class TaskResponse(CreateTask):
    task_id: int

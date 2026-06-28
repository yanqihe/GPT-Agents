from pydantic import BaseModel
from typing import List, Optional


class Task(BaseModel):
    task_id: int
    task_name: str
    description: Optional[str] = None


class TaskListResponse(BaseModel):
    code: int
    message: str
    data: List[Task]
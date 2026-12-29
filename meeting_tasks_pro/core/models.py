from datetime import date
from typing import Literal, TypedDict

from pydantic import BaseModel


class Task(BaseModel):
    task: str
    owner: str       # "Unassigned" if nobody was named
    deadline: str    # YYYY-MM-DD, or "None"
    priority: Literal["High", "Medium", "Low"]
    quote: str       # sentence that proves the task


class TaskList(BaseModel):
    tasks: list[Task]


class State(TypedDict, total=False):
    transcript: str
    today: date
    tasks: list[dict]
    errors: list[str]
    tries: int
    summary: str

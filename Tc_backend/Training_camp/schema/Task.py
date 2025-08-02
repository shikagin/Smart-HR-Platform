from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional
from sqlmodel import Field, Session, SQLModel, create_engine, select
from enum import Enum

from sqlalchemy import Table, Column, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

merge_for_tasks = Table(
    "merge_for_tasks",
    Base.metadata,
    Column("task_id", ForeignKey("tasks.id"), primary_key=True),
    Column("user_id", ForeignKey("users.id"), primary_key=True),
)

class StatusEnum(str, Enum):
    not_started = "not__started"
    in_progress = "in_progress"
    feedback= "feedback"
    finished= "finished"




class TaskBase(SQLModel):
    nameof: str
    description: Optional[str] = None
    status:Optional[StatusEnum] = "Not started"
    deadline: datetime


class Task(TaskBase, table=True):
    id: int
    user_id: int


class TaskCreate(TaskBase):
    user_id: int


class TaskUpdate(TaskBase):
    nameof: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None
    deadline: Optional[datetime] = None


class TaskOut(TaskBase):
    pass
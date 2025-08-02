from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional
from sqlmodel import Field, Session, SQLModel, create_engine, select
from enum import Enum


class MergeBase(SQLModel):
    task_id: int
    user_id: int


class Merge(MergeBase, table=True):
    merge_id: int


class MergeCreate(MergeBase):
    pass


class MergeOut(MergeBase):
    pass

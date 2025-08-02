from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional
from sqlmodel import Field, Session, SQLModel, create_engine, select
from enum import Enum


class CheckBase(SQLModel):
    check_in_time: datetime
    check_out_time: Optional[datetime] = None
    check_in_img: bytes
    check_out_img: Optional[bytes] = None
    validate: bool = False
    is_absent: bool = True
    is_late: bool = False
    is_present: bool = False


class Check(CheckBase, table=True):
    operation_id: int
    user_id: int


class CheckCreate(CheckBase):
    operation_id: int
    user_id: int


class CheckUpdate(CheckBase):
    check_in_time: datetime
    check_out_time: Optional[datetime] = None
    check_in_img: bytes
    check_out_img: Optional[bytes] = None
    validate: bool = False
    is_absent: bool = True
    is_late: bool = False
    is_present: bool = False
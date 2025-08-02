from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional
from sqlmodel import Field, Session, SQLModel, create_engine, select
from enum import Enum


class User_Predict_Base(SQLModel):
    abs_rate: float
    late_rate: float


class User_pred(User_Predict_Base, table=True):
    id: int
    user_id: int

from pydantic import EmailStr
from sqlmodel import SQLModel, Field
from typing import Optional
from enum import Enum

class RoleEnum(str, Enum):
    admin = "admin"
    rh = "rh"
    employee = "employee"

class UserBase(SQLModel):
    email: EmailStr = Field(unique=True, index=True)
    first_name: str
    last_name: str
    contact: str
    role: RoleEnum = Field(default=RoleEnum.employee)

class User(UserBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    password: str = Field(exclude=True)  # Exclude password from default serialization

class UserCreate(UserBase):
    password: str

class UserRead(UserBase):
    id: int

class UserUpdate(SQLModel):
    email: Optional[EmailStr] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    contact: Optional[str] = None
    role: Optional[RoleEnum] = None
    password: Optional[str] = None
    

class UserOut(UserBase):
    pass



class User_Predict_Base(SQLModel):
    abs_rate: float
    late_rate: float

# class User_pred(User_Predict_Base, table = True):
#     id:int
#     user_id:int

class UserOut(User_Predict_Base):
    pass

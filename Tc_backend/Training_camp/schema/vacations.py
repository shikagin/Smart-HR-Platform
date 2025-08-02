from pydantic import EmailStr
from sqlmodel import SQLModel, Field
from typing import Optional
from enum import Enum

class Vacation_Base(SQLModel):
    duration: int =  1
    justification: str =  None
    validate_vac : bool | False
    
class vacation(Vacation_Base, table=True):
    vac_id: Optional[int] = Field(default=None, primary_key=True)
    password: str = Field(exclude=True)  # Exclude password from default serialization



class Create_Vac(Vacation_Base, table = True):
    vac_id: int
    user_id: int

class Vac_Out(Vacation_Base):
    pass

class Vacation_Update(Vacation_Base):
    duration: int | 1
    justification: str | None
    validate_vac : bool | False
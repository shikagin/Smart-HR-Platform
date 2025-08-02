from datetime import datetime
from sqlmodel import SQLModel, Field

class CheckBase(SQLModel):
    check_in_time: datetime
    check_out_time: datetime | None = None
    is_absent: bool = True
    is_present: bool = False
    is_late: bool = False

class Check(CheckBase, table=True):
    operation_id: int = Field(default=None, primary_key=True)
    user_id: int

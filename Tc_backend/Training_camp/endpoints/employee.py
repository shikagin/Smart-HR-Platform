from typing import Annotated, Dict
from fastapi import Depends, FastAPI, HTTPException, Query
from sqlalchemy import func
from sqlmodel import Session, select

from fastapi.security import OAuth2PasswordRequestForm
from schema import Users, Task, vacations, Predict, Merge, checks
from schema.vacations import vacation
from schema.checks import Check
from schema.Users import User, UserOut, UserCreate, UserUpdate
from dbb import get_session

app = FastAPI()


# Dependency to get the current logged-in user (Define `get_logged_in_user`)
def get_logged_in_user(session: Session = Depends(get_session)):
    # Fetch user details from session or token (implementation needed)
    user = session.exec(select(User).where(User.id == 1)).first()  # Replace with proper user ID fetching
    if not user:
        raise HTTPException(status_code=401, detail="User not authenticated.")
    return user


# Endpoint: Create a vacation request
@app.post("/vacations/", response_model=vacation)
def create_vacation_request(
    current_user: Annotated[Users, Depends(get_logged_in_user)],  # Dependency-based parameter
    session: Session = Depends(get_session),  # Dependency-based parameter
    duration: int = Query(..., description="Duration of the vacation in days"),  # Non-default parameter
    justification: str | None = Query(None, description="Justification for the vacation"),  # Default parameter
):
    if current_user.role == "rh":
        raise HTTPException(
            status_code=403,
            detail="Access denied: RH cannot create vacation requests.",
        )

    new_vacation = vacation(
        id=current_user.id,
        duration=duration,
        justification=justification,
        validate_vac=False,
    )

    session.add(new_vacation)
    session.commit()
    session.refresh(new_vacation)
    return new_vacation





# Endpoint: Get vacation status
@app.get("/vacations/status/", response_model=vacation)
def get_vacation_status(
    current_user: Annotated[User, Depends(get_logged_in_user)],
    session: Session = Depends(get_session),
):
    vacation_request = session.exec(
        select(vacations).where(vacations.id == current_user.id)
    ).first()

    if not vacation_request:
        raise HTTPException(
            status_code=404,
            detail="No vacation request found for this user.",
        )
    return vacation_request


# Endpoint: Attendance status
@app.get("/attendance/status/{user_id}", response_model=Dict[str, int])
def get_attendance_status(user_id: int, session: Session = Depends(get_session)):
    results = session.exec(
        select(
            func.count(Check.id).filter(Check.is_present == True).label("present_count"),
            func.count(Check.id).filter(Check.is_absent == True).label("absent_count"),
            func.count(Check.id).filter(Check.is_late == True).label("late_count"),
        ).where(Check.user_id == user_id)
    ).first()

    if not results:
        raise HTTPException(
            status_code=404, detail="No attendance records found for this user."
        )

    return {
        "present_days": results.present_count,
        "absent_days": results.absent_count,
        "late_days": results.late_count,
    }


# Endpoint: Update user
@app.patch("/users/{user_id}", response_model=UserOut)
def update_user(user_id: int, user: UserUpdate, session: Session = Depends(get_session)):
    user_db = session.get(User, user_id)
    if not user_db:
        raise HTTPException(status_code=404, detail="User not found")

    update_data = user.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(user_db, key, value)

    session.commit()
    session.refresh(user_db)
    return user_db


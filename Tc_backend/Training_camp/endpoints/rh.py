from typing import Annotated, List, Dict
from fastapi import FastAPI, Depends, HTTPException, Query
from fastapi.security import OAuth2PasswordBearer
from sqlmodel import Session, select
from sqlalchemy import func
from datetime import datetime
from pydantic import BaseModel
from schema.Users import User, UserOut, UserCreate, UserUpdate
from schema.Task import Task, TaskCreate, TaskUpdate, merge_for_tasks
from schema.vacations import Vacation_Base, Vac_Out
from schema.checks import Check
from schema.Predict import User_pred
import dbb  # assuming you have dbb as a database module for session management


# Define the OAuth2 scheme
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")
app = FastAPI()


# Role-based access control helper function
def check_user_role(current_user: User, required_role: str):
    if current_user.role != required_role:
        raise HTTPException(
            status_code=403,
            detail=f"Access denied: You do not have the required '{required_role}' role to access this resource."
        )


# Users Routes

@app.get("/users/", response_model=List[UserOut])
def read_users(
    token: Annotated[str, Depends(oauth2_scheme)],
    session: dbb.SessionDep,
    offset: int = 0,
    limit: Annotated[int, Query(le=100)] = 100,
) -> List[UserOut]:
    users = session.exec(select(User).offset(offset).limit(limit)).all()
    return users


@app.get("/users/{user_id}", response_model=UserOut)
def read_user(user_id: int, session: dbb.SessionDep) -> UserOut:
    user = session.get(User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@app.patch("/users/{user_id}", response_model=UserOut)
def update_user(user_id: int, user: UserUpdate, session: dbb.SessionDep):
    user_db = session.get(User, user_id)
    if not user_db:
        raise HTTPException(status_code=404, detail="User not found")

    update_data = user.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(user_db, key, value)

    session.add(user_db)
    session.commit()
    session.refresh(user_db)
    return user_db


@app.delete("/users/{user_id}", response_model=UserOut)
def delete_user(user_id: int, session: dbb.SessionDep):
    user = session.get(User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    session.delete(user)
    session.commit()
    return {"message": f"User with ID {user_id} has been deleted successfully"}


# Task Routes

@app.post("/tasks/", response_model=Task)
def create_task(task: TaskCreate, session: dbb.SessionDep):
    user = session.get(User, task.user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    new_task = Task(
        nameof=task.nameof,
        description=task.description,
        status=task.status,
        deadline=task.deadline,
        user_id=task.user_id
    )
    session.add(new_task)
    session.commit()
    session.refresh(new_task)
    return new_task


@app.get("/tasks/", response_model=List[Task])
def read_tasks(session: dbb.SessionDep):
    tasks = session.exec(select(Task)).all()
    return tasks


@app.get("/tasks/{task_id}", response_model=Task)
def read_task(task_id: int, session: dbb.SessionDep):
    task = session.get(Task, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@app.patch("/tasks/{task_id}", response_model=Task)
def update_task(task_id: int, task: TaskUpdate, session: dbb.SessionDep):
    task_db = session.get(Task, task_id)
    if not task_db:
        raise HTTPException(status_code=404, detail="Task not found")

    task_data = task.dict(exclude_unset=True)
    for key, value in task_data.items():
        setattr(task_db, key, value)

    session.add(task_db)
    session.commit()
    session.refresh(task_db)
    return task_db


@app.delete("/tasks/{task_id}", response_model=Task)
def delete_task(task_id: int, session: dbb.SessionDep):
    task = session.get(Task, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    session.delete(task)
    session.commit()
    return task


# Adding an employee to a given task
@app.patch("/tasks/{task_id}/assign", response_model=Task)
def add_employee_to_task(
    task_id: int, 
    first_name: str, 
    last_name: str, 
    session: dbb.SessionDep
):
    task_db = session.get(Task, task_id)
    if not task_db:
        raise HTTPException(status_code=404, detail="Task not found")

    user = session.exec(
        select(User).where((User.first_name == first_name) & (User.last_name == last_name))
    ).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    # Add user to merge_for_tasks
    merge_entry = merge_for_tasks(task_id=task_id, id=user.id)
    session.add(merge_entry)
    session.commit()
    session.refresh(task_db)
    return task_db


# Vacation Routes

@app.get("/vacations/", response_model=List[Vacation_Base])
def get_vacation_requests(
    current_user: User = Depends(get_session),
    session: dbb.SessionDep = Depends(),
):
    check_user_role(current_user, "rh")  # Role check for 'rh' (HR role)

    vacations = session.exec(select(Vacation_Base)).all()
    return vacations


@app.put("/vacations/{vac_id}", response_model=Vacation_Base)
def update_vacation_status(
    vac_id: int,
    validate: bool,
    current_user: User = Depends(get_session),
    session: dbb.SessionDep = Depends(),
):
    check_user_role(current_user, "rh")  # Role check for 'rh' (HR role)

    vacation = session.get(Vacation_Base, vac_id)
    if not vacation:
        raise HTTPException(status_code=404, detail="Vacation request not found")

    vacation.validate_vac = validate
    session.add(vacation)
    session.commit()
    session.refresh(vacation)
    return vacation


# Attendance Routes

class AttendanceRecord(BaseModel):
    check_in_time: datetime
    check_out_time: datetime


@app.get("/attendance/times/{user_id}", response_model=List[AttendanceRecord])
def get_attendance_times(user_id: int, session: dbb.SessionDep):
    records = session.exec(
        select(Check.check_in_time, Check.check_out_time)
        .where(Check.user_id == user_id)
        .order_by(Check.check_in_time)
    ).all()

    if not records:
        raise HTTPException(status_code=404, detail="No attendance records found for this user.")

    return [
        AttendanceRecord(check_in_time=record.check_in_time, check_out_time=record.check_out_time)
        for record in records
    ]


# Attendance statistics
@app.get("/attendance/stats", response_model=List[Dict[str, int]])
def get_all_attendance_stats(session: dbb.SessionDep):
    results = session.exec(
        select(
            Check.user_id,
            func.count().filter(Check.is_absent == True).label("absent_count"),
            func.count().filter(Check.is_late == True).label("late_count"),
        ).group_by(Check.user_id)
    ).all()

    if not results:
        raise HTTPException(status_code=404, detail="No attendance records found for any employee.")

    return [
        {"user_id": result.user_id, "absent_days": result.absent_count, "late_days": result.late_count}
        for result in results
    ]


@app.get("/attendance/status", response_model=List[Dict[str, int]])
def get_all_attendance_status(session: dbb.SessionDep):
    results = session.exec(
        select(
            Check.user_id,
            func.count().filter(Check.is_present == True).label("present_count"),
            func.count().filter(Check.is_absent == True).label("absent_count"),
            func.count().filter(Check.is_late == True).label("late_count"),
        ).group_by(Check.user_id)
    ).all()

    if not results:
        raise HTTPException(status_code=404, detail="No attendance records found for any employee.")

    return [
        {
            "user_id": result.user_id,
            "present_days": result.present_count,
            "absent_days": result.absent_count,
            "late_days": result.late_count,
        }
        for result in results
    ]


@app.get("/attendance/predictions/{user_id}", response_model=Dict[str, float])
def get_employee_predictions(user_id: int, session: dbb.SessionDep):
    prediction = session.exec(
        select(User_pred.abs_rate, User_pred.late_rate).where(User_pred.id == user_id)
    ).first()

    if not prediction:
        raise HTTPException(status_code=404, detail="No prediction records found for this employee.")

    return {"abs_rate": prediction.abs_rate, "late_rate": prediction.late_rate}

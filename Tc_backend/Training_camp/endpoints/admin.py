from datetime import datetime
from fastapi import FastAPI, HTTPException, Depends
from sqlmodel import Session, select
from typing import List
from schema.Users import User, UserCreate, UserOut, UserUpdate
from schema.checks import Check
from dbb import get_session  # Utility to manage database sessions
from authen import get_current_user # Authentication utility for admin
from utils import compare_times  # Assume a utility for time comparison

app = FastAPI()

# Admin creates users
@app.post("/users/", response_model=UserOut)
def create_user(user: UserCreate, session: Session = Depends(get_session), admin: User = Depends(get_current_usere)):
    if admin.role != "admin":
        raise HTTPException(status_code=403, detail="Access denied: Admins only.")
    
    # Create and add the new user
    new_user = User(**user.dict())
    session.add(new_user)
    session.commit()
    session.refresh(new_user)
    return new_user


# Admin performs check-in
@app.post("/checkin/", response_model=Check)
def admin_check_in(
    checkin_data: Check, session: Session = Depends(get_session), admin: User = Depends(get_current_user)
):
    if admin.role != "admin":
        raise HTTPException(status_code=403, detail="Access denied: Admins only.")

    # Facial recognition
    recognized = recognize_user(checkin_data.image_data)
    if not recognized:
        raise HTTPException(status_code=400, detail="Facial recognition failed.")

    # Fetch user
    user = session.get(User, checkin_data.user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found.")
    
    # Record check-in
    now = datetime.now()
    on_time = compare_times(now, user.scheduled_check_in)  # Compare real check-in vs scheduled time
    new_checkin = Check(user_id=user.id, check_in_time=now, is_late=not on_time)
    session.add(new_checkin)
    session.commit()
    return new_checkin


# Admin performs check-out
@app.post("/checkout/", response_model=Check)
def admin_check_out(
    checkout_data: Check, session: Session = Depends(get_session), admin: User = Depends(get_current_user)
):
    if admin.role != "admin":
        raise HTTPException(status_code=403, detail="Access denied: Admins only.")

    # Facial recognition
    recognized = recognize_user(checkout_data.image_data)
    if not recognized:
        raise HTTPException(status_code=400, detail="Facial recognition failed.")

    # Fetch user and latest check-in
    user = session.get(User, checkout_data.user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found.")

    latest_checkin = (
        session.exec(select(Check).where(Check.user_id == user.id).order_by(Check.check_in_time.desc())).first()
    )
    if not latest_checkin or latest_checkin.check_out_time:
        raise HTTPException(status_code=400, detail="No active check-in found for the user.")

    # Record check-out
    now = datetime.now()
    on_time = compare_times(now, user.scheduled_check_out)
    early = now < user.scheduled_check_out

    latest_checkin.check_out_time = now
    latest_checkin.left_on_time = on_time
    latest_checkin.left_early = early
    session.add(latest_checkin)
    session.commit()
    return latest_checkin


# End-of-day absence handler
@app.post("/process_absences/")
def process_absences(session: Session = Depends(get_session), admin: User = Depends(get_current_user)):
    if admin.role != "admin":
        raise HTTPException(status_code=403, detail="Access denied: Admins only.")

    now = datetime.now()
    all_users = session.exec(select(User)).all()

    for user in all_users:
        latest_check = (
            session.exec(select(Check).where(Check.user_id == user.id).order_by(Check.check_in_time.desc())).first()
        )

        if not latest_check or latest_check.check_out_time is None:
            # Mark user absent if no check-in exists or no check-out is recorded
            absent_record = Check(
                user_id=user.id,
                check_in_time=None,
                check_out_time=None,
                is_absent=True,
                is_late=False,
                left_on_time=False,
                left_early=False,
            )
            session.add(absent_record)

    session.commit()
    return {"message": "Absences processed successfully."}

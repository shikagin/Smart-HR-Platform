from fastapi import FastAPI
from routes import root, users

app = FastAPI()

# Include routers
app.include_router(root.router)
app.include_router(users.router)


@app.get("/")
def read_root():
    return {"message": "Welcome to the Training Camp API"}

from fastapi import FastAPI, Depends
from dbb import get_session
from sqlalchemy.exc import OperationalError
from sqlmodel import Session




@app.get("/db-check")
def check_db(session: Session = Depends(get_session)):
    try:
        session.exec("SELECT 1")
        return {"message": "Database connected successfully!"}
    except OperationalError as e:
        return {"error": f"Database connection failed: {e}"}


from fastapi import FastAPI, HTTPException, Depends, Query, BackgroundTasks
from fastapi.security import OAuth2PasswordRequestForm, OAuth2PasswordBearer
from sqlmodel import SQLModel, Session, select
from typing import List, Optional,Annotated
from pydantic import EmailStr
import random
import string
from smtplib import SMTPException
from schema.Users import User,UserOut,UserCreate,UserUpdate
import dbb as database
from utils.jwt_handler import decode_token
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

# Utility Functions 

def hash_password(password: str) -> str:
    # Simulate hashing (use something like bcrypt in production)
    return "hashed_" + password

def generate_random_password(length: int = 10):
    characters = string.ascii_letters + string.digits + "!@#$%^&*()"
    return ''.join(random.choice(characters) for _ in range(length))

def send_email(to: str, subject: str, body: str):
    # Simulate sending email (replace with an actual email-sending logic)
    print(f"Email sent to {to}: {subject}\n{body}")

# Database Dependency (Dummy Session)

def get_session():
    # Dummy database session, replace with actual session in production
    with Session() as session:
        yield session

async def get_current_user(token: Annotated[str, Depends(oauth2_scheme)], session: Session = Depends(database.get_session)):
    user = decode_token(token, session)
    return user

# Authentication Endpoints

@app.post("/token")
def login_for_access_token(
    session: Session = Depends(get_session), form_data: OAuth2PasswordRequestForm = Depends()
):
    user = session.exec(select(User).where(User.email == form_data.username)).first()
    if not user or user.password != hash_password(form_data.password):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return {"access_token": user.email, "token_type": "bearer"}

@app.get("/users/me")
async def read_users_me(current_user: Annotated[User, Depends(get_current_user)]):
    return current_user


# User Management Endpoints

@app.post("/users/", response_model=UserOut)
def create_user(user: UserCreate, session: Session = Depends(get_session)):
    existing_user = session.exec(select(User).where(User.email == user.email)).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    db_user = User(**user.dict(), password=hash_password(user.password))
    session.add(db_user)
    session.commit()
    session.refresh(db_user)
    return db_user

@app.get("/users/", response_model=List[UserOut])
def read_users(
    token: str = Depends(oauth2_scheme),
    session: Session = Depends(get_session),
    offset: int = 0,
    limit: int = Query(default=100, le=100),
):
    return session.exec(select(User).offset(offset).limit(limit)).all()

@app.get("/users/{user_id}", response_model=UserOut)
def read_user(user_id: int, session: Session = Depends(get_session)):
    user = session.get(User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@app.patch("/users/{user_id}", response_model=UserOut)
def update_user(user_id: int, user: UserUpdate, session: Session = Depends(get_session)):
    user_db = session.get(User, user_id)
    if not user_db:
        raise HTTPException(status_code=404, detail="User not found")
    update_data = user.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(user_db, key, value)
    session.add(user_db)
    session.commit()
    session.refresh(user_db)
    return user_db

@app.delete("/users/{user_id}", response_model=dict)
def delete_user(user_id: int, session: Session = Depends(get_session)):
    user = session.get(User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    session.delete(user)
    session.commit()
    return {"message": f"User with ID {user_id} has been deleted successfully"}

@app.post("/users/{user_id}/reset-password")
def admin_reset_password(
    user_id: int,
    background_tasks: BackgroundTasks,
    session: Session = Depends(get_session)
):
    user = session.get(User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    new_password = generate_random_password()
    user.password = hash_password(new_password)
    session.add(user)
    session.commit()
    session.refresh(user)
    subject = "Your Password Has Been Reset"
    body = f"Hello {user.first_name},\n\nYour new password is: {new_password}\n\nPlease change it immediately after logging in."
    try:
        background_tasks.add_task(send_email, user.email, subject, body)
    except SMTPException:
        raise HTTPException(status_code=500, detail="Failed to send email")
    return {"message": "New password has been sent to the user's email."}

@app.post("/users/{user_id}/forgot-password")
def forgot_password(
    user_id: int,
    background_tasks: BackgroundTasks,
    session: Session = Depends(get_session)
):
    user = session.get(User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    new_password = generate_random_password()
    user.password = hash_password(new_password)
    session.add(user)
    session.commit()
    session.refresh(user)
    subject = "Password Reset Request"
    body = f"Hello {user.first_name},\n\nYour password has been reset. Your new password is: {new_password}\n\nPlease change it immediately after logging in."
    try:
        background_tasks.add_task(send_email, user.email, subject, body)
    except SMTPException:
        raise HTTPException(status_code=500, detail="Failed to send email")
    return {"message": "Password reset instructions have been sent to the user's email."}




from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import select, Session
from schema.Users import User
from dbb import get_session

router = APIRouter(prefix="/users", tags=["Users"])

@router.get("/")
def get_users(session: Session = Depends(get_session)):
    try:
        users = session.exec(select(User)).all()
        return users
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching users: {e}")

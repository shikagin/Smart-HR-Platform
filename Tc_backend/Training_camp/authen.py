from typing import Annotated
from datetime import datetime, timedelta
import bcrypt
from jose import JWTError, jwt
from sqlmodel import Session, select
from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from schema.Users import User
from dbb import get_session  # Database session handler
from .config import settings  # Configuration settings for secret keys, etc.

# OAuth2 settings
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

# JWT settings
SECRET_KEY = settings.secret_key
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30


# Utility function to hash a password
def hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")


# Authenticate a user by username and password
async def authenticate_user(username: str, password: str, session: Session) -> User | None:
    user = session.exec(select(User).where(User.email == username)).first()  # Match email
    if user is None:
        return None
    if not bcrypt.checkpw(password.encode("utf-8"), user.pwd_hash.encode("utf-8")):
        return None
    return user


# Create a JWT access token
def create_access_token(data: dict) -> str:
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt


# Decode a JWT token and fetch the associated user
def decode_token(token: str, session: Session) -> User:
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        email: str = payload.get("sub")
        if email is None:
            raise HTTPException(status_code=401, detail="Could not validate credentials")
        user = session.exec(select(User).where(User.email == email)).first()
        if user is None:
            raise HTTPException(status_code=401, detail="User not found")
        return user
    except JWTError:
        raise HTTPException(status_code=401, detail="Could not validate credentials")


# Dependency to get the current logged-in user
async def get_current_user(
    token: Annotated[str, Depends(oauth2_scheme)], 
    session: Session = Depends(get_session)
) -> User:
    user = decode_token(token, session)
    if user is None:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return user


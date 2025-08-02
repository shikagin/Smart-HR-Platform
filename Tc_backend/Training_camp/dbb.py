from sqlmodel import create_engine, Session
from fastapi import HTTPException
from config import settings

# Create engine once at module level
engine = create_engine(settings.database_url, echo=True)

def create_db_and_tables():
    """Initialize database tables"""
    from .schema.Users import SQLModel  # Import here to avoid circular imports
    SQLModel.metadata.create_all(engine)

def get_session():
    """Dependency for database sessions"""
    with Session(engine) as session:
        try:
            yield session
        except Exception as e:
            session.rollback()
            raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")
        finally:
            session.close()
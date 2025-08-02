from pydantic_settings import BaseSettings
from typing import Optional
import os 


class Settings(BaseSettings):
    database_hostname: str = "localhost"
    database_port: int = 5432
    database_name: str = "Training_camp_DB"  # Make sure this matches your actual DB name
    database_username: str = "postgres_db"    # Your PostgreSQL username
    database_password: str = "Yacineesi2023"  # Your PostgreSQL password
    secret_key: str = "hahagotu"
    
    @property
    def database_url(self) -> str:
        return f"postgresql+pg8000://{self.database_username}:{self.database_password}@{self.database_hostname}:{self.database_port}/{self.database_name}"

settings = Settings()


parent = "TRAINING_CAMP"
def get_path(x):
    return os.path.join(parent,x )
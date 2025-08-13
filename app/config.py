import os
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    database_name: str
    database_hostname: str
    database_username: str
    database_password: str
    database_port: str
    secret_key: str
    algorithm: str
    access_token_expire_minutes: int

    class Config:
        # ✅ Always load .env from project root (works for Alembic & FastAPI)
        # env_file = os.path.join(os.path.dirname(os.path.dirname(__file__)), '.env')
        env_file = os.path.join(os.path.dirname(__file__), ".env")



settings = Settings()

import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # Database settings
    DATABASE_URL: str = os.getenv("DATABASE_URL", "postgresql+asyncpg://neondb_owner:npg_4V0XonAWFSat@ep-fragrant-glade-a4p7zkfb-pooler.us-east-1.aws.neon.tech/neondb")

    # Auth settings
    SECRET_KEY: str = os.getenv("SECRET_KEY", "your-secret-key-change-in-production")
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    # Better Auth settings
    BETTER_AUTH_SECRET: str = os.getenv("BETTER_AUTH_SECRET", "")
    BETTER_AUTH_COOKIE_NAME: str = os.getenv("BETTER_AUTH_COOKIE_NAME", "better-auth.session_token")

    class Config:
        env_file = ".env"

settings = Settings()
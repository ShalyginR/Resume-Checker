from pydantic_settings import BaseSettings
from typing import Optional
from pydantic import ConfigDict

class Settings(BaseSettings):
    # Database
    DATABASE_URL: str = "sqlite:///./resume_checker.db"
    
    # JWT
    # TODO: КРИТИЧНО! Hardcoded секретный ключ = уязвимость безопасности!
    # Создайте .env файл и уберите значение по умолчанию
    # См. REVIEW.md секция "Критические проблемы" пункт 2
    SECRET_KEY: str = "your-secret-key-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # AWS
    AWS_ACCESS_KEY_ID: Optional[str] = None
    AWS_SECRET_ACCESS_KEY: Optional[str] = None
    AWS_REGION: str = "us-east-1"
    S3_BUCKET_NAME: Optional[str] = None
    
    # OpenAI
    OPENAI_API_KEY: Optional[str] = None
    
    # Email (SES)
    SES_SENDER_EMAIL: Optional[str] = None

    model_config = ConfigDict(env_file=".env")

settings = Settings()
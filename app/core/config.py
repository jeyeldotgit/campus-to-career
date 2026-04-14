import os
from dataclasses import dataclass
from functools import lru_cache

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:
    """Application settings loaded from environment variables."""

    database_url: str
    redis_url: str
    celery_broker_url: str
    celery_result_backend: str


@lru_cache
def get_settings() -> Settings:
    redis = os.getenv("REDIS_URL", "redis://localhost:6379/0")
    return Settings(
        database_url=os.getenv(
            "DATABASE_URL",
            "postgresql+psycopg2://postgres:postgres@localhost:5432/campus2career",
        ),
        redis_url=redis,
        celery_broker_url=os.getenv("CELERY_BROKER_URL", redis),
        celery_result_backend=os.getenv("CELERY_RESULT_BACKEND", redis),
    )


settings = get_settings()

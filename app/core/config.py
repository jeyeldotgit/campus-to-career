import os
from dataclasses import dataclass
from functools import lru_cache

from dotenv import load_dotenv

load_dotenv()


def _env_bool(name: str, default: bool = False) -> bool:
    v = os.getenv(name)
    if v is None:
        return default
    return v.strip().lower() in ("1", "true", "yes", "on")


@dataclass(frozen=True)
class Settings:
    """Application settings loaded from environment variables."""

    database_url: str
    redis_url: str
    celery_broker_url: str
    celery_result_backend: str
    gemini_api_key: str | None
    playwright_headless: bool
    playwright_browser: str
    celery_task_always_eager: bool


@lru_cache
def get_settings() -> Settings:
    redis = os.getenv("REDIS_URL", "redis://localhost:6379/0")
    gemini = os.getenv("GEMINI_API_KEY")
    return Settings(
        database_url=os.getenv(
            "DATABASE_URL",
            "postgresql+psycopg2://postgres:postgres@localhost:5432/campus2career",
        ),
        redis_url=redis,
        celery_broker_url=os.getenv("CELERY_BROKER_URL", redis),
        celery_result_backend=os.getenv("CELERY_RESULT_BACKEND", redis),
        gemini_api_key=gemini.strip() if gemini and gemini.strip() else None,
        playwright_headless=_env_bool("PLAYWRIGHT_HEADLESS", True),
        playwright_browser=os.getenv("PLAYWRIGHT_BROWSER", "chromium"),
        celery_task_always_eager=_env_bool("CELERY_TASK_ALWAYS_EAGER", False),
    )


settings = get_settings()

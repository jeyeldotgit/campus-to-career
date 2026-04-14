from app.tasks.analytics import run_analytics_task
from app.tasks.etl import run_etl_task
from app.tasks.ml import run_ml_task
from app.tasks.scraping import run_scraping_task


def enqueue_scraping() -> str:
    return str(run_scraping_task.delay().id)


def enqueue_etl() -> str:
    return str(run_etl_task.delay().id)


def enqueue_analytics() -> str:
    return str(run_analytics_task.delay().id)


def enqueue_ml() -> str:
    return str(run_ml_task.delay().id)

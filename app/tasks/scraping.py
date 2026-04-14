from app.pipelines.scrapers import run_scraping_pipeline
from app.tasks.celery_app import celery_app


@celery_app.task(name="scraping.run_scraping", bind=True, max_retries=3)
def run_scraping_task(_self):
    return run_scraping_pipeline()

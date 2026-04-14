from app.pipelines.analytics import run_analytics_pipeline
from app.tasks.celery_app import celery_app


@celery_app.task(name="analytics.run_analytics", bind=True, max_retries=3)
def run_analytics_task(_self):
    return run_analytics_pipeline()

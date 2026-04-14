from app.pipelines.etl import run_etl_pipeline
from app.tasks.celery_app import celery_app


@celery_app.task(name="etl.run_etl", bind=True, max_retries=3)
def run_etl_task(_self):
    return run_etl_pipeline()

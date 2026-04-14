from app.pipelines.ml import run_ml_pipeline
from app.tasks.celery_app import celery_app


@celery_app.task(name="ml.run_ml", bind=True, max_retries=3)
def run_ml_task(_self):
    return run_ml_pipeline()

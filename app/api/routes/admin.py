from fastapi import APIRouter

from app.api.schemas.common import AdminStatusResponse, TaskEnqueueResponse
from app.api.services import admin_service, task_service

router = APIRouter(prefix="/admin", tags=["admin"])


@router.get("/status", response_model=AdminStatusResponse)
async def admin_status() -> AdminStatusResponse:
    data = admin_service.get_admin_status()
    return AdminStatusResponse(**data)


@router.post("/pipelines/scraping/run", response_model=TaskEnqueueResponse)
async def run_scraping_pipeline_job() -> TaskEnqueueResponse:
    task_id = task_service.enqueue_scraping()
    return TaskEnqueueResponse(task_id=task_id)


@router.post("/pipelines/etl/run", response_model=TaskEnqueueResponse)
async def run_etl_pipeline_job() -> TaskEnqueueResponse:
    task_id = task_service.enqueue_etl()
    return TaskEnqueueResponse(task_id=task_id)


@router.post("/pipelines/analytics/run", response_model=TaskEnqueueResponse)
async def run_analytics_pipeline_job() -> TaskEnqueueResponse:
    task_id = task_service.enqueue_analytics()
    return TaskEnqueueResponse(task_id=task_id)


@router.post("/pipelines/ml/run", response_model=TaskEnqueueResponse)
async def run_ml_pipeline_job() -> TaskEnqueueResponse:
    task_id = task_service.enqueue_ml()
    return TaskEnqueueResponse(task_id=task_id)

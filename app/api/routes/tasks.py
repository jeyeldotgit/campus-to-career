from celery.result import AsyncResult
from fastapi import APIRouter

from app.api.schemas.common import TaskStatusResponse
from app.tasks.celery_app import celery_app

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.get("/{task_id}", response_model=TaskStatusResponse)
async def get_task_status(task_id: str) -> TaskStatusResponse:
    result = AsyncResult(task_id, app=celery_app)
    payload = result.result if result.successful() else None
    return TaskStatusResponse(task_id=task_id, state=result.state, result=payload)

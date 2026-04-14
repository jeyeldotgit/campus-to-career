from fastapi import APIRouter

from app.api.services import dataset_service

router = APIRouter(prefix="/datasets", tags=["datasets"])


@router.get("")
async def list_datasets() -> dict:
    return {"items": dataset_service.list_datasets_stub()}

from pydantic import BaseModel, Field


class HealthResponse(BaseModel):
    status: str = "ok"


class AdminStatusResponse(BaseModel):
    status: str
    service: str = "admin"


class TaskEnqueueResponse(BaseModel):
    task_id: str
    status: str = "queued"


class TaskStatusResponse(BaseModel):
    task_id: str
    state: str
    result: object | None = None

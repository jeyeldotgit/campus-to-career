import sys
from contextlib import asynccontextmanager
from pathlib import Path

# Repo root must be on sys.path so `from app...` resolves. Fixes running
# `uvicorn main:app` from inside `app/`; preferred: `uvicorn app.main:app` from repo root.
_root = Path(__file__).resolve().parent.parent
if str(_root) not in sys.path:
    sys.path.insert(0, str(_root))

from fastapi import FastAPI

from app.api.routes import admin, datasets, health, tasks
from app.core.paths import ensure_data_directories


@asynccontextmanager
async def lifespan(_app: FastAPI):
    ensure_data_directories()
    yield


app = FastAPI(
    title="Campus2Career API",
    description="From Campus to Career — admin API and background processing.",
    version="0.1.0",
    lifespan=lifespan,
)

app.include_router(health.router)
app.include_router(admin.router, prefix="/api")
app.include_router(tasks.router, prefix="/api")
app.include_router(datasets.router, prefix="/api")


@app.get("/")
async def read_root() -> dict:
    return {"message": "Welcome to the Campus2Career API"}

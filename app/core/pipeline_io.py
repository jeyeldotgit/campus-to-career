"""Shared path-oriented types for pipelines (no FastAPI / Celery)."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from app.core.paths import StoragePaths, get_storage_paths


@dataclass(frozen=True)
class PipelineRunContext:
    """Explicit IO roots for a pipeline run (avoids relying on process cwd)."""

    storage: StoragePaths

    @classmethod
    def default(cls) -> PipelineRunContext:
        return cls(storage=get_storage_paths())

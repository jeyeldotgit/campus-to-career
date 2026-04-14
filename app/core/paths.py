"""Resolved storage paths for pipeline artifacts (no cwd assumptions)."""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

# Backend repo root: app/core/paths.py -> parents: core, app, backend
BACKEND_ROOT = Path(__file__).resolve().parent.parent.parent


@dataclass(frozen=True)
class StoragePaths:
    """Root directories for raw input, processed output, and exports."""

    backend_root: Path
    raw_dir: Path
    processed_dir: Path
    exports_dir: Path


def _resolve_path(env_value: str | None, default: Path) -> Path:
    if env_value is None or not env_value.strip():
        return default
    p = Path(env_value.strip())
    if p.is_absolute():
        return p.resolve()
    return (BACKEND_ROOT / p).resolve()


def get_storage_paths() -> StoragePaths:
    """Resolve data directories from env with stable defaults under the repo root."""
    data_root = _resolve_path(
        os.getenv("PIPELINE_DATA_ROOT"),
        BACKEND_ROOT / "data",
    )
    raw = _resolve_path(os.getenv("DATA_RAW_DIR"), data_root / "raw")
    processed = _resolve_path(os.getenv("DATA_PROCESSED_DIR"), data_root / "processed")
    exports = _resolve_path(os.getenv("EXPORTS_DIR"), BACKEND_ROOT / "exports")
    return StoragePaths(
        backend_root=BACKEND_ROOT,
        raw_dir=raw,
        processed_dir=processed,
        exports_dir=exports,
    )


def ensure_data_directories() -> StoragePaths:
    """Create raw, processed, and export directories if missing."""
    paths = get_storage_paths()
    for d in (paths.raw_dir, paths.processed_dir, paths.exports_dir):
        d.mkdir(parents=True, exist_ok=True)
    return paths

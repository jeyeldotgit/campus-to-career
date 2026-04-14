# Phase A — Foundations

This document describes **Phase A** of the [ARCH-PLAN-ROADMAP-2026-04-14.md](ARCH-PLAN-ROADMAP-2026-04-14.md): configuration, on-disk layout for pipeline artifacts, and path resolution that does **not** depend on the process current working directory.

---

## Goals

- One predictable way to run the backend from the **repository root** (`backend/`).
- **Explicit data roots** for raw input, processed output, and exports.
- Environment variables documented for **database**, **Redis/Celery**, **pipeline paths**, **Gemini** (later skill extraction), and **Playwright** (later scraper).
- **Optional local development** without a Celery worker when using eager task execution.
- **No database schema changes** for pipelines (deferred until CSV/DB ingestion is ready).

---

## Deliverables (summary)

| Area | What was added |
| ---- | -------------- |
| Paths | `app/core/paths.py` — `BACKEND_ROOT`, `StoragePaths`, `get_storage_paths()`, `ensure_data_directories()` |
| Pipeline context | `app/core/pipeline_io.py` — `PipelineRunContext` for explicit storage roots |
| Settings | `app/core/config.py` — Gemini, Playwright flags, `CELERY_TASK_ALWAYS_EAGER` |
| Celery | `app/tasks/celery_app.py` — eager mode when env is set |
| API startup | `app/main.py` — lifespan ensures data directories exist |
| Env template | `.env.example` — copy to `.env` and adjust |
| Git | `.gitignore` rules for large artifacts under `data/` and `exports/`; `.gitkeep` files keep empty dirs in version control |
| Scraper stub | `app/pipelines/scrapers/pipeline.py` — uses `PipelineRunContext.default()` and logs `raw_dir` |
| Tests | `tests/test_paths.py` — default path layout |

---

## Directory layout

Default locations are under the **backend repo root** (the folder that contains `app/`):

| Path | Purpose |
| ---- | ------- |
| `data/raw/` | Raw pipeline inputs (e.g. scraped JSON in later phases) |
| `data/processed/` | Processed intermediates / outputs |
| `exports/` | Exported artifacts (e.g. CSV for sharing or downstream tools) |

These directories are created on API startup if missing (see `ensure_data_directories()` in `app/main.py`).

---

## Environment variables

Values are loaded with `python-dotenv` from `.env` when present. See `.env.example` for a full template.

### Database and queue

| Variable | Description |
| -------- | ----------- |
| `DATABASE_URL` | SQLAlchemy URL for PostgreSQL (default in code if unset) |
| `REDIS_URL` | Redis URL used for Celery broker/result unless overridden |
| `CELERY_BROKER_URL` | Optional; defaults to `REDIS_URL` |
| `CELERY_RESULT_BACKEND` | Optional; defaults to `REDIS_URL` |

### Local development (Celery)

| Variable | Description |
| -------- | ----------- |
| `CELERY_TASK_ALWAYS_EAGER` | If `1`, `true`, `yes`, or `on`, Celery runs tasks **in the API process** (no worker). **Use only in development**; do not enable in production. |

### Pipeline storage paths

All paths may be **absolute** or **relative to the backend repo root** (`BACKEND_ROOT`).

| Variable | Description |
| -------- | ----------- |
| `PIPELINE_DATA_ROOT` | Base for `data/` content; default is `<repo>/data` |
| `DATA_RAW_DIR` | Override for raw directory; default `<PIPELINE_DATA_ROOT>/raw` |
| `DATA_PROCESSED_DIR` | Override for processed directory; default `<PIPELINE_DATA_ROOT>/processed` |
| `EXPORTS_DIR` | Export directory; default `<repo>/exports` |

### Future phases (documented in Phase A)

| Variable | Used in |
| -------- | ------- |
| `GEMINI_API_KEY` | Skill extraction pipeline (Phase E+) |
| `PLAYWRIGHT_HEADLESS` | Scraper (Phase B+); default `true` |
| `PLAYWRIGHT_BROWSER` | Scraper (Phase B+); default `chromium` |

---

## Code reference

### `app/core/paths.py`

- **`BACKEND_ROOT`**: Resolved from `app/core/paths.py` location (not `cwd`).
- **`get_storage_paths()`**: Returns a frozen **`StoragePaths`** dataclass with `backend_root`, `raw_dir`, `processed_dir`, `exports_dir`.
- **`ensure_data_directories()`**: Creates the three directories and returns `StoragePaths`.

### `app/core/pipeline_io.py`

- **`PipelineRunContext`**: Holds `storage: StoragePaths`. Use **`PipelineRunContext.default()`** so pipelines do not assume the current working directory.

### `app/core/config.py`

- **`Settings`**: Includes `gemini_api_key`, `playwright_headless`, `playwright_browser`, `celery_task_always_eager`, plus DB/Redis URLs.
- **`get_settings()`** is cached with `lru_cache`; restart the process after changing environment variables.

### `app/tasks/celery_app.py`

- If `settings.celery_task_always_eager` is true, sets `task_always_eager` and `task_eager_propagates` on the Celery app.

---

## Git and large files

Under `data/raw`, `data/processed`, and `exports`, **file contents are ignored** by git, but **`.gitkeep`** files keep the directories in the repository. Commit real datasets or exports only if your team policy allows it (often they stay local or in object storage).

---

## Tests

From the `backend/` directory:

```powershell
.\venv\Scripts\python.exe -m unittest tests.test_paths -v
```

---

## Out of scope (later phases)

Phase A does **not** include:

- Real JobStreet scraping (Phase B).
- CSV staging or ETL (Phases C–D).
- Gemini skill extraction (Phase E).
- New Alembic migrations solely for pipeline file layout.

---

## Related documents

- [ARCH-PLAN-ROADMAP-2026-04-14.md](ARCH-PLAN-ROADMAP-2026-04-14.md) — full roadmap.
- [coding-rules.md](coding-rules.md) — layer boundaries and import rules.
- [system-reqs.md](system-reqs.md) — system functional requirements.

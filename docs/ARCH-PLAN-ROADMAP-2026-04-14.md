# ARCH-PLAN-ROADMAP-2026-04-14

**Developer roadmap** for the Campus2Career / Job Market Intelligence backend, aligned with [system-reqs.md](system-reqs.md), [hld.md](hld.md), [lld.md](lld.md), and [coding-rules.md](coding-rules.md).

**Status:** Planning — implementation begins after reviewer sign-off on this roadmap (and per-module plans as needed).

**Scope note:** This roadmap assumes an **8-week capstone-style** timeline: ship a thin vertical slice early, then deepen quality and coverage.

---

## 1. Goals and sequencing

### 1.1 Delivery order (your priority)

| Order | Track | Outcome |
| ----- | ----- | ------- |
| 1 | **Scraper** | Repeatable JobStreet (PH) collection: listing → detail → stable raw artifact |
| 2 | **Dataset generation (CSV)** | Canonical **staging CSV** suitable for downstream ETL and the skill pipeline |
| 3 | **ETL pipeline** | Cleaning, dedupe, normalization, optional skill column prep per system requirements |
| 4 | **Rest of system** | Analytics (SDI, trends), ML placeholder, **admin** orchestration and observability |

This matches functional areas in system requirements: data collection → dataset generation → ETL → analytics → future ML.

### 1.2 Standalone modules already available

| Document | Role | Key deps | Output |
| -------- | ---- | -------- | ------ |
| [standalon-modules-docs/scraper.md](standalon-modules-docs/scraper.md) | Two-step scrape: listing (`jobstreet_jobs.json`) → detail (`jobstreet_jobs_detailed.json`) | Playwright, BeautifulSoup | JSON files |
| [standalon-modules-docs/Job_Skill_Pipeline.md](standalon-modules-docs/Job_Skill_Pipeline.md) | Load CSV → preprocess → Gemini extract → normalize to taxonomy → CSV | Gemini API, asyncio | `extracted_skills.csv` (and related) |

**Integration principle:** Keep pipeline code **framework-agnostic** (no FastAPI/Celery inside pipeline cores). The API layer only **orchestrates** via services and background tasks ([coding-rules.md](coding-rules.md)).

---

## 2. Target module map (conceptual)

| Module | Purpose | Suggested home in monolith |
| ------ | ------- | --------------------------- |
| **jobstreet-scrape** | Listing + detail scrape, politeness, paths/config | `app/pipelines/scrapers/` (pure functions + thin IO adapters) |
| **dataset-export** | JSON → validated **canonical CSV** (column contract for ETL + skill pipeline) | `app/pipelines/datasets/` or under `scrapers/` as `export_csv.py` |
| **etl-core** | Clean, dedupe, title normalization, merge with extracted skills later | `app/pipelines/etl/` |
| **skill-extraction** (optional phase split) | Gemini batch extract + taxonomy normalize | `app/pipelines/skills/` *or* wrapped calls into vendored `pipeline/` package |
| **analytics** | SDI, skill trends | `app/pipelines/analytics/` |
| **admin-api** | Trigger jobs, list datasets, task status | Existing `app/api/` routes + services |

Folder names can match [lld.md](lld.md); add `pipelines/skills/` or `pipelines/extraction/` if that clarifies boundaries versus generic `etl/`.

---

## 3. Phased roadmap

### Phase A — Foundations (short)

**Documentation:** [phase-a-foundations.md](phase-a-foundations.md)

**Purpose:** One runnable path from repo root: env vars, artifact directories, Celery/Redis optional for local dev.

- **Module name:** `core-config-storage`
- **Folder structure:** Reuse `app/core/`, add explicit **data roots** (e.g. `data/raw/`, `data/processed/`, `exports/`) in docs and `.gitignore` rules for large artifacts.
- **Pipeline integration:** Pipelines read/write via **path parameters** or config objects — no global cwd assumptions (standalone docs today assume script directory).
- **Sync vs background:** Local dev may run scraper **synchronously** in a subprocess or direct Python call; production should use **Celery** for scrape + heavy ETL ([hld.md](hld.md)).
- **DB schema changes:** None required until you promote CSV to PostgreSQL.
- **Interfaces:** `run_scraping_pipeline(config) -> dict` with `records_processed`, output paths, errors ([coding-rules.md](coding-rules.md) logging).
- **Risks:** Path drift between Windows dev and deployment — mitigate with config objects and documented defaults.

**Exit:** Env template documents `PLAYWRIGHT_*`, optional `GEMINI_API_KEY`, output directories. Implemented details: [phase-a-foundations.md](phase-a-foundations.md).

---

### Phase B — Scraper (first vertical slice)

**Purpose:** Integrate the **two-step** JobStreet flow from [scraper.md](standalon-modules-docs/scraper.md) into the monolith pipeline layer.

- **Module name:** `jobstreet-scraper`
- **Purpose:** Produce **detailed job JSON** (or equivalent in-memory structure) with fields aligned to system requirements: title, company, location, salary, description, and a stable **posting id** for joins.
- **Folder structure:** `app/pipelines/scrapers/` — `listing.py`, `detail.py`, `orchestrator.py` (names illustrative).
- **Pipeline integration:** Refactor standalone scripts into **importable functions**; keep Playwright lifecycle in one place; avoid duplicating browser install docs — document `playwright install chromium` in README.
- **Sync vs background:** **Celery task** wraps `run_scraping_pipeline()`; API returns `task_id`. Long runs and rate limits belong off the request thread.
- **DB schema changes:** None in v1 if you persist to JSON/CSV only.
- **Interfaces exposed:** Admin route already stubbed — extend service to pass **search URL**, **max pages**, **output basename** via schema.
- **Risks:**
  - **Site HTML changes** — brittle selectors; mitigate with integration tests against saved fixtures and clear failure logs.
  - **ToS / legal** — document acceptable use and throttling (DELAY, max pages).
  - **Windows encoding** — preserve UTF-8 handling from standalone script.

**Exit:** One admin-triggered job produces `jobstreet_jobs_detailed.json` (or configured path) with logged record counts.

---

### Phase C — Dataset generation (CSV)

**Purpose:** Turn raw scrape output into a **single staging CSV** that both **ETL** and the **Job Skill pipeline** can consume.

- **Module name:** `staging-dataset-csv`
- **Purpose:** Define a **column contract** (minimum columns: ids, title, company, location, salary, full description text, source, scraped_at). Write `jobstreet_live_ph.csv` (name per [Job_Skill_Pipeline.md](standalon-modules-docs/Job_Skill_Pipeline.md)) or a documented equivalent.
- **Folder structure:** `app/pipelines/datasets/` or `app/pipelines/scrapers/export.py`.
- **Pipeline integration:** Pure Python transform JSON → CSV (stdlib `csv` or pandas — align with team preference; keep pipeline testable without DB).
- **Sync vs background:** Usually fast enough to run **in-process** after scrape in the same Celery task *or* as a second task — choose based on file size; avoid blocking FastAPI.
- **DB schema changes:** None.
- **Interfaces:** `build_staging_csv(input_json_path, output_csv_path) -> dict` with row counts.
- **Risks:** Schema drift between scrape JSON and skill pipeline loader — mitigate with a **versioned schema** (e.g. `dataset_version` column or manifest JSON).

**Exit:** Stable CSV artifact path documented; admin or filesystem can locate latest export.

---

### Phase D — ETL pipeline

**Purpose:** Implement system-reqs ETL: **cleaning**, **duplicate removal**, **job title normalization**, and preparation for skill fields (raw or extracted).

- **Module name:** `etl-core`
- **Purpose:** Input staging CSV → **cleaned** CSV and/or DB-ready rows.
- **Folder structure:** `app/pipelines/etl/` — discrete steps as functions for unit tests.
- **Pipeline integration:** No Gemini here unless you deliberately collapse phases; skill extraction can stay a **separate pipeline** (Phase E) that consumes the same staging CSV per [Job_Skill_Pipeline.md](standalon-modules-docs/Job_Skill_Pipeline.md).
- **Sync vs background:** **Celery** for large files.
- **DB schema changes (optional):** If you load PostgreSQL here, introduce tables e.g. `job_listing`, `ingestion_run` with Alembic — defer until CSV quality is proven.
- **Interfaces:** `run_etl_pipeline(paths, options) -> dict` with metrics (rows in/out, duplicates dropped).
- **Risks:** Dedupe keys (URL vs hash vs title+company) — document the rule; changing keys invalidates trend series.

**Exit:** Cleaned dataset artifact + repeatable metrics in logs.

---

### Phase E — Skill extraction (Job Skill pipeline)

**Purpose:** Integrate [Job_Skill_Pipeline.md](standalon-modules-docs/Job_Skill_Pipeline.md) — loader, preprocess, Gemini extractor, normalizer, optional aggregator.

- **Module name:** `skill-extraction`
- **Purpose:** Produce `extracted_skills.csv` (and related) for analytics.
- **Folder structure:** Either `app/pipelines/skills/` importing a **vendored copy** of the standalone `pipeline/` package, or a git submodule / private package — pick one for maintainability.
- **Pipeline integration:** Expose `run_skill_pipeline(dry_run, batch_size) -> dict`. **Do not** import FastAPI/Celery inside core extractors.
- **Sync vs background:** **Always async job** (Celery); Gemini calls are slow and quota-sensitive.
- **DB schema changes:** Optional tables for `skill_mention`, `extraction_run` — defer until needed for admin UI.
- **Interfaces:** Output CSV paths + token usage summary (from existing logger patterns in standalone doc).
- **Risks:**
  - **API cost and quotas** — batch size tuning, dry-run in admin, circuit breaking.
  - **Taxonomy gaps** — `skills.json` maintenance process.

**Exit:** End-to-end: staging CSV → extracted skills CSV with logged usage.

---

### Phase F — Analytics and ML placeholder

**Purpose:** [system-reqs.md](system-reqs.md) Skill Demand Index and trend analysis; ML marked future.

- **Module name:** `analytics-core` / `ml-future`
- **Purpose:** Compute metrics from **normalized skills + job volumes**; stub ML.
- **Folder structure:** `app/pipelines/analytics/`, `app/pipelines/ml/` (stubs already exist — replace with real logic).
- **Pipeline integration:** Read from PostgreSQL **or** processed CSV for capstone speed.
- **Sync vs background:** Analytics jobs as Celery; small aggregates could be sync — profile first.
- **DB schema changes:** Optional `metric_snapshot` table.
- **Interfaces:** `run_analytics_pipeline() -> dict` with SDI outputs path or IDs.
- **Risks:** Defining SDI formula incorrectly — document formula in `docs/` and validate on toy data.

**Exit:** One or two charts/tables worth of metrics exported or queryable.

---

### Phase G — Admin and system completion

**Purpose:** Operationalize [README-admin.md](../README-admin.md): dataset upload/listing, pipeline triggers, **task monitoring**, configuration.

- **Module name:** `admin-surface`
- **Purpose:** Safe orchestration only — **no business logic in routes** ([coding-rules.md](coding-rules.md)).
- **Folder structure:** Extend `app/api/routes/` (admin, datasets, tasks), `app/api/services/`, optional `app/repositories/` when DB appears.
- **Pipeline integration:** Services enqueue tasks; return task ids; tasks wrap pipelines.
- **Sync vs background:** HTTP handlers stay **fast**; all heavy work in Celery.
- **DB schema changes:** As needed for **users**, **runs**, **artifacts metadata**.
- **Interfaces:** OpenAPI contracts for list datasets, trigger pipelines, get task status (partially present).
- **Risks:** Authentication/authorization not yet in scope — add before any public deployment.

**Exit:** Admin can run scrape → CSV → ETL → skill extraction with visible status and artifact locations.

---

## 4. Sync vs background (summary)

| Workload | Recommendation |
| -------- | ---------------- |
| Scrape (Playwright) | Background (Celery) |
| JSON → CSV staging | Background if chained with scrape; else quick task |
| ETL on large CSV | Background |
| Gemini skill extraction | Background |
| Analytics | Background unless dataset is tiny |
| Admin HTTP | Sync only for enqueue + status reads |

---

## 5. Cross-cutting risks

| Risk | Mitigation |
| ---- | ---------- |
| Standalone repos diverge from monolith | Copy-once with clear “upstream” note, or package the standalone as installable |
| Secret handling (Gemini) | Env-only; never commit keys; restrict admin routes in production |
| Legal/ethics of scraping | Rate limits, documented purpose, respect site terms |
| 8-week scope creep | Freeze Phase B–E schema early; defer LinkedIn/Indeed to stretch goals |

---

## 6. Suggested milestones (example)

| Week block | Focus |
| ---------- | ----- |
| 1–2 | Phase A–B: scraper integrated, artifact on disk |
| 3 | Phase C: staging CSV contract + export |
| 4–5 | Phase D–E: ETL + skill CSV (Gemini) |
| 6 | Phase F: SDI/trends MVP |
| 7–8 | Phase G: admin UX, hardening, docs, demo |

Adjust to your course deadlines.

---

## 7. Sign-off

| Role | Name | Date | Approved |
| ---- | ---- | ---- | -------- |
| Reviewer | | | ☐ |

---

## 8. Next documents

After roadmap approval, optionally add focused artifacts:

- `ARCH-PLAN-jobstreet-scraper-<date>.md`
- `ARCH-PLAN-staging-csv-<date>.md`
- `ARCH-PLAN-etl-core-<date>.md`
- `ARCH-PLAN-skill-extraction-<date>.md`

Each should repeat the architect checklist: folder structure, integration, sync vs async, DB, interfaces, risks.

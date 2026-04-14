# Development Workflow

This document defines the recommended workflow when implementing features.

---

# Feature Development Order

Develop features in the following order.

1. Pipeline
2. Task
3. Service
4. Route

---

# Step 1 — Implement Pipeline

Create the pipeline logic first.

Example:

pipelines/scrapers/jobstreet.py

Goal:

Return structured data.

Test the pipeline locally.

---

# Step 2 — Create Celery Task

Wrap the pipeline with a task.

Example:

tasks/scraping.py

The task should only call the pipeline.

---

# Step 3 — Create Service

Service coordinates the task call.

Responsibilities:

- Validate parameters
- Enqueue Celery task

---

# Step 4 — Create API Route

Expose functionality through HTTP endpoints.

Example:

POST /admin/run-scraper

Route should call the service.

---

# Testing Strategy

Pipelines

Unit test directly without Celery.

Tasks

Integration test with Celery worker.

Routes

Test using API client.

---

# Feature Expansion

When adding new features:

1. Add module to pipeline
2. Wrap with Celery task
3. Expose through service
4. Add API route

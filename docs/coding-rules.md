# Coding Rules

This document defines coding standards for the project.

---

# Layer Responsibilities

API Layer

- Handles HTTP requests
- Performs validation
- Calls service layer

Service Layer

- Handles business logic
- Enqueues tasks

Task Layer

- Wraps pipeline functions
- Handles retries

Pipeline Layer

- Implements business logic

---

# Import Rules

Allowed dependency direction:

routes → services → tasks → pipelines

Disallowed dependencies:

pipelines → tasks  
pipelines → api

Pipelines must not import:

- FastAPI
- Celery

---

# Function Naming

Use clear naming conventions.

Pipeline functions:

run\_\*\_pipeline()

Example:

run_scraping_pipeline()

---

Celery tasks:

\*\_task()

Example:

run_scraping_task()

---

Scrapers:

scrape\_\*

Example:

scrape_jobstreet()

---

# Code Design Principles

Follow these principles:

Single Responsibility  
Each function performs one task.

Pure Pipelines  
Pipeline logic should be deterministic and testable.

Thin Wrappers  
Tasks and routes should be lightweight.

---

# Logging

Every pipeline should log:

- start time
- end time
- number of records processed
- errors

---

# Error Handling

Pipelines should:

- raise meaningful exceptions
- allow Celery to retry failures

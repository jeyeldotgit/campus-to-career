# Low Level Design

## Project Structure

app/
├── api/
│ ├── routes/
│ ├── schemas/
│ └── services/
│
├── tasks/
│ ├── scraping.py
│ ├── etl.py
│ ├── analytics.py
│ └── ml.py
│
├── pipelines/
│ ├── scrapers/
│ ├── etl/
│ ├── analytics/
│ └── ml/
│
└── models/

---

# API Layer

## Routes

Routes define HTTP endpoints.

Example:

POST /admin/run-scraper

Responsibilities:

- Parse request
- Call service layer

Routes must not contain business logic.

---

# Service Layer

Services coordinate application actions.

Example responsibilities:

- Validate business rules
- Call Celery tasks
- Return task IDs

Example flow:

route → service → enqueue task

---

# Task Layer

Celery tasks are thin wrappers around pipelines.

Example:

run_scraping_task()

Responsibilities:

- Call pipeline functions
- Handle retries

Tasks must not contain business logic.

---

# Pipeline Layer

Pipelines contain the main processing logic.

Example:

run_scraping_pipeline()

Steps:

1. scrape_jobstreet()
2. scrape_linkedin()
3. scrape_indeed()
4. merge results
5. store raw jobs

Pipelines should be pure Python and independently testable.

---

# Models Layer

SQLAlchemy models define database schema.

Examples:

JobListing  
Dataset  
SkillMetric

Responsibilities:

- Define tables
- Handle ORM mapping

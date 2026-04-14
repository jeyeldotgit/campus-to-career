# System Requirements

## Overview

The Job Market Intelligence System is a backend platform designed to collect, process, and analyze job market data through automated scraping and data pipelines.

The system uses an **asynchronous architecture** where the API layer triggers background jobs executed by worker processes. This ensures long-running operations such as scraping and data processing do not block API requests.

Architecture style:

- Modular monolith
- MVC API layer
- Asynchronous task workers
- Pipeline-based data processing

---

# Functional Requirements

## 1. Data Collection

The system must scrape job listings from multiple job platforms.

Supported sources:

- JobStreet
- LinkedIn
- Indeed

Each job record should include:

- job_title
- company
- location
- salary
- job_description
- skills

---

## 2. Data Processing (ETL)

The system must process raw job data through ETL pipelines.

Processing steps include:

- Data cleaning
- Skill extraction
- Job title normalization
- Duplicate removal

---

## 3. Dataset Generation

The system must generate structured datasets for analysis.

Output formats:

- CSV datasets
- Database tables

---

## 4. Analytics

The system must compute job market metrics including:

- Skill Demand Index (SDI)
- Skill trend analysis

---

## 5. Machine Learning (Future Module)

The system should support machine learning pipelines for:

- Demand prediction
- Skill forecasting
- Job market trend modeling

---

# Non-Functional Requirements

## Performance

- API response time: < 500ms
- Long-running jobs must run asynchronously

---

## Scalability

- Worker processes must scale horizontally
- Multiple pipelines can run in parallel

---

## Reliability

- Tasks must support retries
- Failures must be logged

---

## Observability

System must provide:

- Task status tracking
- Pipeline logging
- Worker monitoring

---

# Technology Stack

| Layer          | Technology |
| -------------- | ---------- |
| API            | FastAPI    |
| Task Queue     | Celery     |
| Message Broker | Redis      |
| Database       | PostgreSQL |
| ORM            | SQLAlchemy |
| Serialization  | Pydantic   |
| Deployment     | Docker     |

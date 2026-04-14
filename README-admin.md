# From Campus to Career – System Overview

## Project Description

**From Campus to Career** is a platform designed to bridge the gap between **academic training and workforce readiness**. The system provides tools for administrators to manage datasets, tasks, and processing pipelines that analyze and generate insights related to career preparation, employment trends, and student readiness.

The platform is built using a **modular monolith architecture** with clear separation of responsibilities across the API, background processing, and pipeline layers. This approach ensures scalability while maintaining maintainability during early development stages.

---

# System Architecture

The project follows a **layered architecture** composed of:

- **MVC API Layer**
- **Service Layer**
- **Task Queue System**
- **Processing Pipeline Layer**
- **Data Layer**

This architecture allows synchronous user interactions while heavy computations are handled asynchronously.

---

# High-Level Architecture Flow

Client / Admin UI
│
▼
API Layer (MVC)
Controllers → Schemas → Services
│
▼
Queue System
(Celery / Redis)
│
▼
Background Tasks
│
▼
Pipeline Layer
(Data Processing & Analysis)
│
▼
Database / Storage

---

# Project Structure

app/
├── api/ # MVC layer for HTTP endpoints
│ ├── routes/ # Controllers (admin, tasks, datasets)
│ ├── schemas/ # Pydantic models (validation & serialization)
│ └── services/ # Business logic and queue interaction
│
├── tasks/ # Celery task definitions (thin wrappers)
│
├── pipelines/ # Data processing pipelines
│
├── core/ # Core configurations and utilities
│
├── models/ # Database models
│
├── repositories/ # Data access layer
│
└── main.py # Application entry point

---

# Key Components

## API Layer

The API layer handles all incoming requests from the **Admin UI or external clients**.

Responsibilities:

- Request validation
- Routing
- Response formatting
- Delegating business logic to services

Key Technologies:

- FastAPI
- Pydantic

---

## Service Layer

The service layer acts as a **bridge between the API and the task queue**.

Responsibilities:

- Business logic
- Validation
- Enqueuing background jobs
- Coordination with repositories

---

## Task Layer

The task layer defines **background jobs executed asynchronously**.

Responsibilities:

- Trigger pipelines
- Handle long-running computations
- Process datasets

Key Technologies:

- Celery
- Redis

---

## Pipeline Layer

Pipelines handle **complex data processing workflows**.

Responsibilities:

- Data ingestion
- Transformation
- Analysis
- Result generation

Pipelines allow the system to run **multi-step processes** reliably and asynchronously.

---

## Data Layer

The data layer manages persistent storage.

Responsibilities:

- Database models
- Data access logic
- Query abstraction

Possible Technologies:

- PostgreSQL
- SQLAlchemy

---

# Admin System

The initial version focuses on the **Admin interface**, which enables administrators to:

- Upload and manage datasets
- Trigger processing pipelines
- Monitor task execution
- View results and analytics
- Manage system configurations

This design ensures that once the admin infrastructure is stable, the **user-facing platform can scale on top of it**.

---

# Scalability Strategy

The system is designed with scalability in mind:

### Modular Monolith

Benefits:

- Faster development
- Easier refactoring
- Clear module boundaries

### Asynchronous Processing

Heavy operations run through **Celery workers**, preventing API blocking.

### Pipeline Abstraction

Pipelines allow:

- Reusable workflows
- Independent processing stages

---

# Summary

The **From Campus to Career** platform is designed to provide a scalable and maintainable system for managing career-readiness data and workflows.

By combining:

- **MVC API design**
- **Background job processing**
- **Pipeline-based data workflows**

the system ensures both **performance and extensibility** as the platform grows.

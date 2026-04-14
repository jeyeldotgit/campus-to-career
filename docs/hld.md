# High Level Design

## Architecture Overview

The system follows a **Modular Monolith with Asynchronous Workers**.

The architecture separates responsibilities into layers:

1. API Layer (MVC)
2. Task Queue
3. Worker Layer
4. Pipeline Layer
5. Storage Layer

---

# Architecture Flow

User / Admin Request
↓
FastAPI API Layer
↓
Service Layer
↓
Celery Task Queue
↓
Redis Broker
↓
Worker Nodes
↓
Pipeline Execution
↓
Database / Dataset Storage

---

# Core Layers

## 1. API Layer (MVC)

Responsibilities:

- Handle HTTP requests
- Validate inputs
- Serialize responses
- Trigger background tasks

Components:

Routes  
Controllers handling endpoints.

Schemas  
Pydantic models for request/response validation.

Services  
Application logic bridging API and task queue.

---

## 2. Task Queue

The task queue handles background execution.

Responsibilities:

- Queue long-running jobs
- Distribute jobs to workers
- Retry failed tasks

Technologies:

- Redis
- Celery

---

## 3. Worker Layer

Workers process queued tasks asynchronously.

Responsibilities:

- Consume queued tasks
- Execute pipelines
- Handle retries

Workers can scale horizontally to process multiple jobs simultaneously.

---

## 4. Pipeline Layer

Pipelines contain the **core business logic**.

Examples:

Scraping Pipeline  
ETL Pipeline  
Analytics Pipeline  
Machine Learning Pipeline

Pipelines are pure Python modules and do not depend on:

- FastAPI
- Celery

---

## 5. Storage Layer

Data is stored in:

PostgreSQL

- job listings
- cleaned datasets
- analytics results

File storage

- CSV dataset exports

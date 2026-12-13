
# API to PostgreSQL ETL Pipeline

A Python-based ETL (Extract, Transform, Load) pipeline that retrieves data from a REST API, processes it using Pandas, performs data quality checks, and loads the results into PostgreSQL.

This project demonstrates fundamental Data Engineering concepts, including API integration, data transformation, database connectivity, UPSERT operations, and idempotent pipeline execution.

## Project Overview

The pipeline retrieves post records from the JSONPlaceholder REST API and stores them in a PostgreSQL database.

The objective is to build an ETL workflow while understanding how data moves from an external source into a relational database.

## Architecture

```mermaid
flowchart TD
    A[JSONPlaceholder API] --> B[Python Requests]
    B --> C[Extract JSON Data]
    C --> D[Pandas DataFrame]
    D --> E[Data Quality Checks]
    E --> F[SQLAlchemy]
    F --> G[PostgreSQL]
    G --> H[SQL Verification]
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Requests | REST API integration |
| Pandas | Data transformation |
| SQLAlchemy | Database connectivity |
| Psycopg2 | PostgreSQL driver |
| PostgreSQL | Relational database |
| Docker | Database containerization |
| DBeaver | Database management |
| Git | Version control |
| GitHub | Source code hosting |

## ETL Workflow

### 1. Extract

The pipeline sends an HTTP GET request to:

`https://jsonplaceholder.typicode.com/posts`

The API returns JSON data containing post records.

Python Requests handles API communication, including HTTP error handling and request timeout.

### 2. Transform

The extracted JSON data is converted into a Pandas DataFrame.

### 3. Data Quality Checks

The pipeline performs the following checks:

- Dataset dimensions (rows and columns)
- Missing values
- Duplicate records
- Column data types

### 4. Load

The transformed records are loaded into PostgreSQL using SQLAlchemy and Psycopg2.

Destination table: `api_posts`

The loading process uses PostgreSQL UPSERT:

`INSERT ... ON CONFLICT (id) DO UPDATE`

This inserts new records or updates existing records without creating duplicate IDs.

### 5. Verification

The pipeline verifies database contents using SQL:

```sql
SELECT
    COUNT(*) AS total_records,
    COUNT(DISTINCT id) AS unique_ids
FROM api_posts;
```

## Idempotency

The pipeline implements idempotent loading through PostgreSQL UPSERT operations.

Repeated execution with the same source records does not increase the number of records in the destination table.

| Execution | Total Records |
|---|---:|
| Run 1 | 100 |
| Run 2 | 100 |
| Run 3 | 100 |

Final result: 100 records with 100 unique IDs.

## Project Structure

```text
api-to-postgres/
├── .gitignore
├── extract.py
├── load.py
├── requirements.txt
└── README.md
```

Database credentials are stored in a local `.env` file and excluded from version control.

## Prerequisites

- Python 3
- Docker Desktop with WSL2 integration
- PostgreSQL accessible on port 5432
- Git

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/zafrilll/api-to-postgres-etl.git
cd api-to-postgres-etl
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure database credentials

Create a local `.env` file:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=manufacturing_db
DB_USER=dataengineer
DB_PASSWORD=your_postgres_password
```

Replace the password with your own PostgreSQL password.

Do not commit `.env` to GitHub.

### 5. Run the pipeline

```bash
python load.py
```

The pipeline extracts API records, transforms the data, loads it into PostgreSQL, and verifies the final record count.

## Current Implementation

- REST API data extraction
- JSON to Pandas DataFrame conversion
- Basic data quality checks
- PostgreSQL database integration
- UPSERT operations
- Idempotent loading
- Database record verification
- Basic error handling

## Future Improvements

- Retry mechanisms for API failures
- Schema drift detection
- Stronger data validation
- Invalid record quarantine
- Logging and monitoring
- Incremental data loading
- Automated testing with Pytest
- Workflow orchestration using Apache Airflow
- Data transformation using dbt
- Manufacturing-focused data pipeline

## Project Status

Currently under development.

This project is part of an ongoing Data Engineering learning and portfolio development journey.

---

**Author:** Zafrill

**GitHub:** https://github.com/zafrilll

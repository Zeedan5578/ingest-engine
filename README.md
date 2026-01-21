# Ingest Engine

A data ingestion engine that loads CSV and Excel data into PostgreSQL using psycopg3.

## Overview

This ingest engine is designed to process CSV and Excel files containing company data and load them into a PostgreSQL database. The process follows an ETL (Extract, Transform, Load) pattern:

1. **Staging**: Data is initially loaded into a staging table
2. **Transform**: Data is validated and transformed
3. **Load**: Valid data is upserted into the main Companies table

## Prerequisites

- Python 3.7+
- PostgreSQL database
- Required Python packages (see requirements.txt)

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd ingest-engine
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Set up your database and configure environment variables in `.env`:
   ```env
   DB_NAME=your_database_name
   DB_USER=your_username
   DB_PASSWORD=your_password
   DB_HOST=localhost
   DB_PORT=5432
   ```

## Usage

Run the ingest engine with a CSV file:

```bash
python ingest_engine/main.py path/to/your/csv/file.csv
```

## Project Structure

```
ingest-engine/
├── prisma/                     # Prisma schema files
├── ingest_engine/              # Main application code
│   ├── db/                     # Database connection utilities
│   ├── staging/                # Staging logic (CSV -> staging table)
│   ├── transform/              # Transformation and validation logic
│   ├── load/                   # Loading logic (staging -> main table)
│   └── main.py                 # Entry point
├── requirements.txt            # Python dependencies
├── .env                        # Environment variables
└── create_sample_csv.py        # Utility to create sample CSV for testing
```

## How It Works

1. **Staging Phase**: The `company_loader.py` reads the CSV file and inserts data into a temporary staging table with basic structure validation.

2. **Transformation Phase**: The `company_transformer.py` validates the data according to business rules and marks records as valid/invalid.

3. **Loading Phase**: The `company_upsert.py` transfers valid records from the staging table to the main Companies table, handling duplicates via upsert.

## Running Tests

To create a sample CSV file for testing:
```bash
python create_sample_csv.py
```

Then run the ingest engine:
```bash
python ingest_engine/main.py sample_companies.csv
```

## Database Schema

The engine creates two main tables:

1. `company_staging` - Temporary table for raw CSV data with validation flags
2. `Companies` - Main table for validated company data
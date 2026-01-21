-- ingest_schema.sql

CREATE TABLE ingest_jobs (
    id UUID PRIMARY KEY,
    source TEXT,
    filename TEXT,
    status TEXT CHECK (status IN ('PENDING','PROCESSING','COMPLETED','FAILED')),
    total_rows INT DEFAULT 0,
    success_rows INT DEFAULT 0,
    failed_rows INT DEFAULT 0,
    started_at TIMESTAMP DEFAULT NOW(),
    finished_at TIMESTAMP
);

CREATE TABLE staging_companies (
    ingest_job_id UUID,
    cin TEXT,
    name TEXT,
    status TEXT,
    incorporation_date DATE,
    raw_row JSONB,
    row_number INT,
    is_valid BOOLEAN DEFAULT true,
    error TEXT,
    category TEXT,
    sub_category TEXT,
    registered_address TEXT,
    registered_city TEXT,
    registered_state TEXT,
    registered_postal_code TEXT,
    business_activity TEXT,
    authorized_capital BIGINT,
    paid_up_capital BIGINT,
    validation_errors TEXT,
    updated_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE ingest_errors (
    id SERIAL PRIMARY KEY,
    ingest_job_id UUID,
    row_number INT,
    error_message TEXT
);

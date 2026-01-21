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

-- Test companies table for storing raw CSV data with all columns
CREATE TABLE test_companies (
    id SERIAL PRIMARY KEY,
    stateCode TEXT,
    rocName TEXT,
    cin TEXT,
    company TEXT,
    companyType TEXT,
    companyOrigin TEXT,
    registrationNumber TEXT,
    dateOfIncorporation DATE,
    emailAddress TEXT,
    whetherListedOrNot TEXT,
    companyCategory TEXT,
    companySubcategory TEXT,
    classOfCompany TEXT,
    authorisedCapital TEXT,
    paidUpCapital TEXT,
    contribution TEXT,
    mainDivision TEXT,
    mainDivisionDescription TEXT,
    streetAddress TEXT,
    streetAddress2 TEXT,
    city TEXT,
    state TEXT,
    postalCode TEXT,
    addressType TEXT,
    DirectorDIN TEXT,
    DirectorFirstName TEXT,
    DirectorLastName TEXT,
    DirectorEmailAddress TEXT,
    DirectorMobileNumber TEXT,
    DirectorPermanentAddressLine2 TEXT,
    DirectorPermanentCity TEXT,
    DirectorPermanentState TEXT,
    DirectorPermanentPincode TEXT,
    DirectorPresentAddressLine2 TEXT,
    DirectorPresentCity TEXT,
    DirectorPresentState TEXT,
    DirectorPresentPincode TEXT,
    DirectorGender TEXT,
    DirectorNationality TEXT,
    DirectorResidentOfIndia TEXT,
    DirectorCitizenOfIndia TEXT,
    row_number INT,
    is_valid BOOLEAN DEFAULT true,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

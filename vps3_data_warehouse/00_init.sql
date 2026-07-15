-- Bootstrap script for the PostgreSQL warehouse on VPS3
-- Creates the base schemas, required extensions, and shared audit tables.

CREATE SCHEMA IF NOT EXISTS public;

CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION IF NOT EXISTS pg_trgm;
CREATE EXTENSION IF NOT EXISTS btree_gist;

CREATE SCHEMA IF NOT EXISTS stage;
CREATE SCHEMA IF NOT EXISTS ods;
CREATE SCHEMA IF NOT EXISTS nds;
CREATE SCHEMA IF NOT EXISTS dds;

CREATE TABLE IF NOT EXISTS public.etl_batch_log (
    batch_id UUID PRIMARY KEY,
    batch_name VARCHAR(255),
    started_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    finished_at TIMESTAMPTZ,
    status VARCHAR(20) NOT NULL CHECK (status IN ('RUNNING', 'SUCCESS', 'FAILED')),
    rows_extracted INTEGER DEFAULT 0,
    rows_loaded INTEGER DEFAULT 0,
    rows_rejected INTEGER DEFAULT 0,
    rows_upserted INTEGER DEFAULT 0,
    error_message TEXT
);

CREATE TABLE IF NOT EXISTS public.reject_records (
    reject_id BIGSERIAL PRIMARY KEY,
    batch_id UUID REFERENCES public.etl_batch_log(batch_id) ON DELETE SET NULL,
    process_type SMALLINT NOT NULL CHECK (process_type IN (1, 2, 3)),
    source_table VARCHAR(100),
    reject_reason TEXT,
    row_data JSONB,
    rejected_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_reject_records_batch_id ON public.reject_records (batch_id);
CREATE INDEX IF NOT EXISTS idx_reject_records_process_type ON public.reject_records (process_type);

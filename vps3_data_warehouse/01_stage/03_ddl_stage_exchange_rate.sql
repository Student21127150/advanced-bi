CREATE SCHEMA IF NOT EXISTS stage;

CREATE TABLE IF NOT EXISTS stage.stage_exchange_rate (
    id UUID PRIMARY KEY,
    rate_date TEXT,
    base_currency TEXT,
    quote_currency TEXT,
    rate TEXT,
    source_system TEXT NOT NULL DEFAULT 'FRANKFURTER',
    batch_id UUID,
    extracted_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE SCHEMA IF NOT EXISTS ods;

CREATE TABLE IF NOT EXISTS ods.exchange_rate (
    rate_date DATE NOT NULL,
    base_currency CHAR(3) NOT NULL DEFAULT 'VND',
    quote_currency CHAR(3) NOT NULL DEFAULT 'USD',
    rate NUMERIC(18, 10) NOT NULL,
    vnd_per_usd NUMERIC(18, 6) NOT NULL,
    source_system VARCHAR(50) DEFAULT 'FRANKFURTER',
    batch_id UUID NOT NULL,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW(),
    CONSTRAINT uq_ods_exchange_rate UNIQUE (rate_date, base_currency, quote_currency)
);

CREATE INDEX IF NOT EXISTS idx_ods_exchange_rate_rate_date ON ods.exchange_rate (rate_date);

CREATE SCHEMA IF NOT EXISTS dds;

CREATE TABLE IF NOT EXISTS dds.dim_time (
    time_key INT PRIMARY KEY,
    year SMALLINT NOT NULL,
    quarter SMALLINT NOT NULL,
    month SMALLINT NOT NULL,
    CONSTRAINT uq_dim_time UNIQUE (year, month)
);

CREATE TABLE IF NOT EXISTS dds.dim_currency (
    currency_key SERIAL PRIMARY KEY,
    currency_code CHAR(3) NOT NULL UNIQUE,
    currency_name VARCHAR(100) NOT NULL
);

INSERT INTO dds.dim_currency (currency_code, currency_name)
VALUES ('VND', 'Vietnamese Dong'), ('USD', 'US Dollar')
ON CONFLICT (currency_code) DO NOTHING;

CREATE TABLE IF NOT EXISTS dds.dim_country (
    country_key BIGSERIAL PRIMARY KEY,
    country_code CHAR(3) NOT NULL,
    country_name TEXT NOT NULL,
    continent TEXT,
    region TEXT,
    is_current BOOLEAN NOT NULL DEFAULT TRUE,
    version INT NOT NULL DEFAULT 1,
    effective_date DATE NOT NULL DEFAULT '-infinity'::DATE,
    expiry_date DATE NOT NULL DEFAULT 'infinity'::DATE,
    batch_id UUID,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE UNIQUE INDEX IF NOT EXISTS uq_dds_dim_country_current
    ON dds.dim_country (country_code)
    WHERE is_current IS TRUE;

CREATE TABLE IF NOT EXISTS dds.dim_product (
    product_key BIGSERIAL PRIMARY KEY,
    hs_code VARCHAR(8) NOT NULL,
    hs_version VARCHAR(10) NOT NULL DEFAULT 'HS2017',
    hs_chapter CHAR(2),
    hs_heading CHAR(4),
    chapter_name TEXT,
    heading_name TEXT,
    product_name TEXT,
    is_current BOOLEAN NOT NULL DEFAULT TRUE,
    version INT NOT NULL DEFAULT 1,
    effective_date DATE NOT NULL DEFAULT '-infinity'::DATE,
    expiry_date DATE NOT NULL DEFAULT 'infinity'::DATE,
    batch_id UUID,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE UNIQUE INDEX IF NOT EXISTS uq_dds_dim_product_current
    ON dds.dim_product (hs_code, hs_version)
    WHERE is_current IS TRUE;

CREATE TABLE IF NOT EXISTS dds.dim_fta (
    fta_key SERIAL PRIMARY KEY,
    fta_bk UUID NOT NULL,
    fta_name TEXT,
    fta_code VARCHAR(50),
    agreement_type TEXT,
    scope TEXT,
    enforcement_year SMALLINT,
    status TEXT,
    is_current BOOLEAN NOT NULL DEFAULT TRUE,
    version INT NOT NULL DEFAULT 1,
    effective_date DATE NOT NULL DEFAULT '-infinity'::DATE,
    expiry_date DATE NOT NULL DEFAULT 'infinity'::DATE,
    batch_id UUID,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE UNIQUE INDEX IF NOT EXISTS uq_dds_dim_fta_current
    ON dds.dim_fta (fta_bk)
    WHERE is_current IS TRUE;

CREATE TABLE IF NOT EXISTS dds.dim_fta_country (
    fta_key INT NOT NULL REFERENCES dds.dim_fta (fta_key),
    country_key BIGINT NOT NULL REFERENCES dds.dim_country (country_key),
    PRIMARY KEY (fta_key, country_key)
);

CREATE TABLE IF NOT EXISTS dds.fact_exchange_rate (
    rate_key BIGSERIAL PRIMARY KEY,
    time_key INT NOT NULL REFERENCES dds.dim_time (time_key),
    base_currency_key INT NOT NULL REFERENCES dds.dim_currency (currency_key),
    quote_currency_key INT NOT NULL REFERENCES dds.dim_currency (currency_key),
    rate_date DATE NOT NULL,
    rate_raw NUMERIC(18, 10),
    exchange_rate NUMERIC(18, 6) NOT NULL,
    source_system VARCHAR(50),
    batch_id UUID,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    CONSTRAINT uq_dds_fact_exchange_rate UNIQUE (rate_date, base_currency_key, quote_currency_key)
);

CREATE TABLE IF NOT EXISTS dds.fact_trade_transaction (
    trade_key BIGSERIAL PRIMARY KEY,
    time_key INT NOT NULL REFERENCES dds.dim_time (time_key),
    product_key BIGINT NOT NULL REFERENCES dds.dim_product (product_key),
    partner_key BIGINT NOT NULL REFERENCES dds.dim_country (country_key),
    fta_keys INTEGER[],
    flow_type BOOLEAN NOT NULL,
    source_system VARCHAR(20),
    value NUMERIC(18, 6),
    quantity NUMERIC(18, 6),
    unit VARCHAR(20),
    value_vnd NUMERIC(18, 2),
    batch_id UUID,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    CONSTRAINT uq_dds_fact_trade_transaction UNIQUE (time_key, product_key, partner_key, flow_type, source_system)
);

CREATE INDEX IF NOT EXISTS idx_dds_fact_trade_transaction_fta_keys ON dds.fact_trade_transaction USING GIN (fta_keys);

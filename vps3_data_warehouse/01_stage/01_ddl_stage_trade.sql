CREATE SCHEMA IF NOT EXISTS stage;

CREATE TABLE IF NOT EXISTS stage.stage_text (
    id UUID PRIMARY KEY,
    country TEXT,
    goods TEXT,
    flow_type BOOLEAN,
    quantity NUMERIC,
    value NUMERIC,
    month SMALLINT,
    year INT,
    batch_id UUID,
    extracted_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS stage.stage_csv (
    id UUID PRIMARY KEY,
    period TEXT,
    cmd_code TEXT,
    cmd_desc TEXT,
    reporter_iso TEXT,
    reporter_desc TEXT,
    partner_iso TEXT,
    partner_desc TEXT,
    flow_code TEXT,
    flow_desc TEXT,
    primary_value NUMERIC,
    cif_value NUMERIC,
    fob_value NUMERIC,
    net_wgt NUMERIC,
    qty NUMERIC,
    qty_unit TEXT,
    mot_code TEXT,
    mot_desc TEXT,
    batch_id UUID,
    extracted_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS stage.stage_db (
    id BIGSERIAL PRIMARY KEY,
    exporter_name TEXT,
    importer_name TEXT,
    product_code TEXT,
    product_label TEXT,
    year INT,
    month INT,
    period TEXT,
    value_usd_k NUMERIC,
    batch_id TEXT,
    extracted_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE SCHEMA IF NOT EXISTS stage;

CREATE TABLE IF NOT EXISTS stage.stage_aptiad (
    id UUID PRIMARY KEY,
    aptiad_no INT,
    title TEXT,
    members_raw TEXT,
    agreement_name TEXT,
    agreement_status TEXT,
    agreement_scope TEXT,
    agreement_type TEXT,
    goods_metadata TEXT,
    services_metadata TEXT,
    investment_metadata TEXT,
    chapter_terms TEXT,
    chapter_coverage TEXT,
    provisions_text TEXT,
    wto_notification_text TEXT,
    source_link TEXT,
    source_file TEXT,
    snapshot_date DATE,
    batch_id UUID,
    extracted_at TIMESTAMPTZ DEFAULT NOW()
);

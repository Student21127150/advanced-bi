---
description: Guidance for the ITC Trade Map extraction pipeline into stage.stage_db
applyTo: "**/vps2_data_integration/**/*.py"
---

# ITC Trade Map → Stage Pipeline Guide

## Purpose
This instruction documents the extraction and staging flow for ITC Trade Map data sourced from the dedicated VPS1 database `trademap_db` into `stage.stage_db`.

## Architecture Overview

```text
VPS1 trademap_db (country/product/trade_record) -> vps2_data_integration/01_extract/extract_trademap.py
                                               -> vps2_data_integration/03_load/load_stage_db.py
                                               -> vps3_data_warehouse/01_stage/01_ddl_stage_trade.sql
                                               -> vps2_data_integration/run_pipeline.py
```

## Component Map

| Layer | Path | Responsibility |
| --- | --- | --- |
| Extract | vps2_data_integration/01_extract/extract_trademap.py | Read data from VPS1 source database |
| Transform | vps2_data_integration/02_transform/transform_trademap_source.py | Normalize text, infer period, cast numeric values |
| Load | vps2_data_integration/03_load/load_stage_db.py | Load curated rows into `stage.stage_db` |
| Pipeline | vps2_data_integration/run_pipeline.py | Execute the ETL phase sequence |
| Warehouse DDL | vps3_data_warehouse/01_stage/01_ddl_stage_trade.sql | Define the target staging table |

## Source Schema (VPS1)

The upstream source database should expose at least:

```sql
country(id, name)
product(code, label)
trade_record(id, exporter_id, importer_id, product_code, year, month, value_usd_k)
```

## Extract SQL Pattern

```sql
SELECT
    tr.id,
    c1.name AS exporter_name,
    c2.name AS importer_name,
    p.code AS product_code,
    p.label AS product_label,
    tr.year,
    tr.month,
    tr.value_usd_k
FROM trade_record tr
JOIN country c1 ON c1.id = tr.exporter_id
JOIN country c2 ON c2.id = tr.importer_id
JOIN product p ON p.code = tr.product_code;
```

## Dual-Database Connection Pattern

Use a dual-database pattern with a helper such as `get_vps1_engine()` or similar:

```python
# Example pattern
engine = get_vps1_engine()
with engine.connect() as conn:
    result = conn.execute(text(sql))
```

If the hostname is not resolvable inside Docker, fall back to `localhost` with the mapped VPS1 port.

## Text Normalization Rules

- Fix mojibake issues such as `\x99` or `™` where possible
- Normalize Unicode text before loading into stage
- Preserve original values in rejected rows when parsing fails
- Use `latin-1`/`cp1252` fallback logic when reading source files if needed

## Period Derivation

The staging period should be derived from year/month:

- `period` = `YYYYMM` (for example `202501`)
- `year` and `month` should be stored separately when possible

## Stage Table DDL

```sql
CREATE SCHEMA IF NOT EXISTS stage;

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
    extracted_at TIMESTAMPTZ
);
```

## Comparison With `stage_csv`

| Aspect | `stage_csv` | `stage_db` |
| --- | --- | --- |
| Source | UN Comtrade CSV files | Trade Map database on VPS1 |
| Shape | Broad trade data export | Country/product trade records |
| Granularity | Transaction-like rows | Source-oriented rows with exporter/importer context |
| Main challenge | Column rename and numeric parsing | Dual DB extraction and text normalization |

## Integration into Pipeline Phases

The Trade Map pipeline should run in the `extract-stage` phase group alongside other staging loads.

## Run and Debug Commands

```bash
python vps2_data_integration/01_extract/extract_trademap.py
python vps2_data_integration/02_transform/transform_trademap_source.py
python vps2_data_integration/03_load/load_stage_db.py
python vps2_data_integration/run_pipeline.py --phase extract-stage
```

Useful SQL checks:

```sql
SELECT COUNT(*) FROM stage.stage_db;
SELECT * FROM stage.stage_db LIMIT 20;
```

## Production Environment Variables

| Name | Required | Purpose |
| --- | --- | --- |
| `VPS1_DB_HOST` | Yes | Hostname for the VPS1 source database |
| `VPS1_POSTGRES_PORT` | Yes | Port for the VPS1 PostgreSQL service |
| `VPS1_DB_USER` | Yes | Source database user |
| `VPS1_POSTGRES_PASSWORD` | Yes | Source database password |
| `VPS1_POSTGRES_DB` or `TRADEMAP_DB_NAME` | Yes | Source database name |
| `TRADEMAP_MIN_VALUE_USD` | Optional | Minimum trade threshold filter |

## Source-of-Truth Chain

```text
Raw Trade Map files / database -> VPS1 trademap_db -> ETL extract module -> stage.stage_db -> ODS/warehouse layers
```

## Common Issues

| Issue | Likely Cause | Resolution |
| --- | --- | --- |
| Connection failure | Wrong host/port or Docker DNS issue | Use fallback localhost mapping |
| Mojibake text | Encoding mismatch | Normalize text and repair known characters |
| Missing year/month | Source row incomplete | Reject rows or infer from filename if available |
| Duplicate rows | Repeated ingestion | Apply upsert or truncate before load |

## Design Principles

- Idempotent: safe to rerun
- Preserve lineage with `batch_id` and `extracted_at`
- Keep the source-specific logic isolated from warehouse logic
- Use defensive parsing for text, numbers, and dates

## Version History

| Version | Date | Notes |
| --- | --- | --- |
| 1.0 | 2026-07-15 | Initial guidance for Trade Map to staging |

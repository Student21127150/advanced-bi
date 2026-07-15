---
description: Guidance for the UN Comtrade CSV extraction pipeline into stage.stage_csv
applyTo: "**/vps2_data_integration/**/*.py"
---

# UN Comtrade CSV → Stage Pipeline Guide

## Purpose
This instruction documents the ETL path for loading UN Comtrade CSV files into the staging table `stage.stage_csv` in the data warehouse.

## Architecture Overview

```text
vps1_data_sources/raw_data/csv_source/  ->  vps2_data_integration/01_extract/extract_csv.py
                                              ->  vps2_data_integration/02_transform/transform_csv_source.py
                                              ->  vps2_data_integration/03_load/load_stage_csv.py
                                              ->  vps3_data_warehouse/01_stage/01_ddl_stage_trade.sql
                                              ->  vps2_data_integration/run_pipeline.py
```

## Component Map

| Layer | Path | Responsibility |
| --- | --- | --- |
| Extract | vps2_data_integration/01_extract/extract_csv.py | Read raw CSV files from VPS1 raw data folder |
| Transform | vps2_data_integration/02_transform/transform_csv_source.py | Normalize columns, cast values, prepare staging rows |
| Load | vps2_data_integration/03_load/load_stage_csv.py | Create or truncate stage table and load rows |
| Pipeline | vps2_data_integration/run_pipeline.py | Execute the ETL phase sequence |
| Warehouse DDL | vps3_data_warehouse/01_stage/01_ddl_stage_trade.sql | Define the target stage table |

## Required Columns
The extract step should retain the following columns at minimum:

- `typeCode`
- `freqCode`
- `reporterCode`
- `reporterISO`
- `reporterDesc`
- `flowCode`
- `flowDesc`
- `partnerCode`
- `partnerISO`
- `partnerDesc`
- `cmdCode`
- `cmdDesc`
- `qty`
- `cifvalue`
- `fobvalue`
- `primaryValue`
- `period`

## Pandas Flags and Rationale

| Flag | Value | Reason |
| --- | --- | --- |
| `encoding` | `latin-1` | UN Comtrade exports often include Latin-1 encoded text |
| `index_col=False` | `False` | Avoid unintended index columns during `to_sql` or CSV writes |
| `usecols` | Required column list | Reduce memory pressure and avoid unnecessary parsing |
| `dtype` | Explicit override where possible | Prevent coercion errors during staging load |

## Column Rename Map

| Source column | Target column |
| --- | --- |
| `reporterISO` | `reporter_iso` |
| `reporterDesc` | `reporter_desc` |
| `partnerISO` | `partner_iso` |
| `partnerDesc` | `partner_desc` |
| `flowCode` | `flow_code` |
| `flowDesc` | `flow_desc` |
| `cmdCode` | `cmd_code` |
| `cmdDesc` | `cmd_desc` |
| `primaryValue` | `primary_value` |
| `cifvalue` | `cif_value` |
| `fobvalue` | `fob_value` |
| `qty` | `qty` |
| `period` | `period` |

## Stage Table DDL

```sql
CREATE SCHEMA IF NOT EXISTS stage;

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
    batch_id TEXT,
    extracted_at TIMESTAMPTZ
);
```

## Dtype Override Guidance for `to_sql`

| Column | Suggested dtype |
| --- | --- |
| `id` | `VARCHAR` or `UUID` depending on generator |
| `period` | `TEXT` |
| `primary_value` | `NUMERIC` |
| `cif_value` | `NUMERIC` |
| `fob_value` | `NUMERIC` |
| `net_wgt` | `NUMERIC` |
| `qty` | `NUMERIC` |
| `qty_unit` | `TEXT` |
| `batch_id` | `TEXT` |
| `extracted_at` | `TIMESTAMPTZ` |

## Integration into Pipeline Phases

The Comtrade pipeline should run in the `extract-stage` group:

1. Extract raw CSV rows
2. Transform into normalized staging shape
3. Load into `stage.stage_csv`
4. Optionally validate row counts and null rates

## Run and Debug Commands

```bash
python vps2_data_integration/01_extract/extract_csv.py
python vps2_data_integration/02_transform/transform_csv_source.py
python vps2_data_integration/03_load/load_stage_csv.py
python vps2_data_integration/run_pipeline.py --phase extract-stage
```

Useful debug checks:

```sql
SELECT COUNT(*) FROM stage.stage_csv;
SELECT * FROM stage.stage_csv LIMIT 20;
```

## Common Issues

| Issue | Likely Cause | Resolution |
| --- | --- | --- |
| Missing columns | Source file changed format | Update the required-column list |
| Encoding errors | File is not Latin-1 | Verify source file and fallback to `latin-1` |
| Duplicate rows | Re-run without truncation | Ensure stage table is truncated before load |
| Null numeric values | Inconsistent source formatting | Cast carefully and reject invalid rows |
| Wrong column names | Rename map drifted | Align transform step with this reference |

## Dependencies and Environment Variables

| Name | Required | Purpose |
| --- | --- | --- |
| `RAW_DATA_PATH` | Yes | Base directory for raw source files |
| `DB_HOST` | Yes | Target warehouse host |
| `DB_NAME` | Yes | Target warehouse database |
| `DB_USER` | Yes | Target warehouse user |
| `POSTGRES_PASSWORD` | Yes | Target warehouse password |
| `APP_ENV` | Optional | Runtime environment label |
| `LOG_LEVEL` | Optional | Logging verbosity |

## Design Principles

- Idempotent: each run should be safe to repeat
- Separate ETL concerns: extract, transform, load in separate steps
- Defensive typing: validate numeric values and reject bad rows
- Preserve lineage: include `batch_id` and `extracted_at`

## Version History

| Version | Date | Notes |
| --- | --- | --- |
| 1.0 | 2026-07-15 | Initial guidance for UN Comtrade CSV to staging |

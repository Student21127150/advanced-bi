---
name: etl-stage-to-ods
description: Guidance for moving curated stage data into typed ODS tables with business rules.
---

# ETL Stage to ODS

## When to Use
Use this skill when data has already been loaded into stage.* and must be promoted into typed ODS tables such as ods.trade_transaction or ods.fta.

Trigger: “stage data is ready, load into ODS”, “I need to apply business rules and upsert into ODS”, “the pipeline needs chunked, reliable stage-to-ODS loading”.

## Two Pipelines in This Project

| Pipeline | Source | Target |
| --- | --- | --- |
| Trade transactions | stage.stage_csv + stage.stage_text + stage.stage_db | ods.trade_transaction |
| FTA metadata | stage.stage_aptiad | ods.fta |

## Workflow
1. Extract from stage tables into a normalized intermediate shape.
2. Apply business rules and country enrichment.
3. Transform the data into the ODS grain and type it properly.
4. Merge or upsert into ODS using bulk SQL operations.
5. Chunk large loads and log rejected rows for auditability.
6. Advance watermarks and validate the final row counts.

- Reference: [Stage extraction pattern](references/EXTRACT-STAGE.md)
- Reference: [Business rules](references/BUSINESS-RULES.md)
- Reference: [Country enrichment](references/COUNTRY-ENRICHMENT.md)
- Reference: [ODS upsert pattern](references/UPSERT-ODS.md)

## Key Rules
- Use execute_values for bulk UPSERTs into ODS tables.
- Chunk loads to stay within memory and transaction limits.
- Keep ODS business keys stable and explicit.
- Preserve late-arriving flags and watermark state for downstream recovery.

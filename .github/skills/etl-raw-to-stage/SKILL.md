---
name: etl-raw-to-stage
description: Guidance for moving raw source data into stage tables for the warehouse pipeline.
---

# ETL Raw to Stage

## When to Use
Use this skill when raw data from files or source systems needs to be landed into the staging layer before downstream ODS processing.

Trigger: “raw files are available and need to land in stage tables”, “new Comtrade/NSO/Trade Map/APTIAD extract must be staged”, “I need a safe handoff from raw_data to stage.*”.

## Workflow
1. Review the source layout and define the batch scope.
2. Create or validate the target stage table DDL.
3. Extract records from the source into temporary files or in-memory batches.
4. Normalize column names, null handling, and basic typing.
5. Load the records into the appropriate stage table with batch lineage.
6. Validate row counts and reject counts before promoting data to ODS.

- Reference: [DDL staging](references/DDL-STAGE.md)
- Reference: [Extraction pattern](references/EXTRACT.md)
- Reference: [Transformation pattern](references/TRANSFORM.md)
- Reference: [Load pattern](references/LOAD-STAGE.md)

## Key Rules
- Keep stage tables wide, append-friendly, and schema-light.
- Preserve raw values and avoid premature business logic.
- Always include batch_id and extracted_at for lineage.
- Treat stage as an immutable landing area rather than a curated business layer.

## Source-Specific Notes

| Source | Recommended target | Notes |
| --- | --- | --- |
| UN Comtrade CSV | stage.stage_csv | Use latin-1 input, preserve original fields, and rename to snake_case. |
| NSO text export | stage.stage_text | Keep raw text and numeric values as close to source as possible. |
| Trade Map database | stage.stage_db | Use a single canonical staging shape and filter low-value rows early. |
| APTIAD export | stage.stage_aptiad | Preserve wide metadata columns and parse snapshot metadata at load time. |

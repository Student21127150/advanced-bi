# DDL Stage Reference

Use stage tables as a schema-light landing zone for each source. Keep them append-friendly and preserve the raw source representation as closely as possible.

## Recommended pattern

- Add batch_id and extracted_at to every stage table.
- Prefer nullable text or varchar columns for raw source values.
- Avoid complex constraints or business logic in stage tables.
- Make each load idempotent at the table level by truncating or replacing the full staging slice for the batch.

## Example shape

- stage.stage_csv: raw Comtrade fields plus lineage columns.
- stage.stage_text: raw NSO values plus lineage columns.
- stage.stage_db: Trade Map-derived rows plus lineage columns.
- stage.stage_aptiad: wide metadata table with text-first columns.

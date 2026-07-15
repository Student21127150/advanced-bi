# Upsert Reference

ODS load patterns should be idempotent and safe to run repeatedly.

## Recommended approach

- Use bulk SQL upserts rather than row-by-row inserts.
- Keep the business key visible and stable in the merge logic.
- Handle conflicts explicitly and update only the columns that should change.
- Use batch_id and timestamps to support traceability.

## Practical notes

- If the same logical row arrives again, avoid duplicates in the ODS table.
- When numeric values are duplicated in the same batch, sum them if the semantics require it.
- Log rejected rows before they are dropped so the cause can be diagnosed later.

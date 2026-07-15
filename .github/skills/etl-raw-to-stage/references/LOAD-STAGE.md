# Load Stage Reference

Loading into stage tables should be explicit, auditable, and batch-oriented.

## Checklist

- Create the target stage table if absent.
- Clear or replace the target batch slice before loading.
- Use a single insert operation per batch for consistency.
- Log row counts and rejections for each load.

## Recommended behavior

- Prefer a full-reload pattern for stage tables when the load is rebuilding from scratch.
- Keep the batch_id and extracted_at values attached to every record.
- Validate counts before advancing to the next ETL phase.

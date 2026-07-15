# ODS Upsert Reference

Use bulk UPSERT logic when loading into ODS so that re-runs are safe and performant.

## Pattern

- Use execute_values for large batches.
- Build an upsert statement keyed by the ODS business key.
- Handle numeric accumulation carefully when the same logical row is encountered more than once.
- Record rejected rows and preserve the batch context.

## Practical guidance

- Keep the upsert statement deterministic.
- When a conflict occurs, prefer update semantics that preserve the latest valid values.
- Separate row-level rejection from the main insert path for easier diagnostics.

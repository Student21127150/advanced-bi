# Extract from Stage Reference

The stage-to-ODS pipeline should pull from the stage layer only after the source data has been landed and normalized.

## Guidance

- Read from stage tables using a single consistent query contract.
- Keep the input shape aligned with the eventual ODS grain.
- Filter out known-empty records before transformation if the source is noisy.
- Track the batch being processed so auditability is preserved.

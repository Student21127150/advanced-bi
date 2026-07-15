# Extract Reference

Extraction should focus on bringing data from the source into a consistent staging boundary without applying business rules.

## Checklist

- Read from files, APIs, or database sources using a source-specific extractor.
- Keep the output row shape simple and line up with the target stage table.
- Capture the source filename or system name for traceability.
- Write temporary intermediate files when the source is large or streaming.

## Good practice

- For CSVs, preserve the original column names until transformation time.
- For database extracts, use a single SQL statement and keep the join logic explicit.
- Record the extraction batch in the load metadata so later steps can be audited.

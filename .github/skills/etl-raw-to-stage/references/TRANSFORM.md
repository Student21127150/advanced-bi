# Transform Reference

Transformation for raw-to-stage should focus only on normalization and basic validation.

## Patterns

- Rename columns to snake_case as early as possible.
- Convert obvious numeric-like values to compatible types when the target stage table requires it.
- Trim whitespace and normalize null tokens.
- Preserve invalid or ambiguous values for later review instead of silently dropping them.

## Practical rule

- Keep stage data close to the source truth; do not apply complex business logic here.
- If a column is unclear, preserve the raw text and log a rejection later.

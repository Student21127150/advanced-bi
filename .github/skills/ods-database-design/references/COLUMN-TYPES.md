# Column Type Reference

Use strong column types in ODS tables so the layer is ready for downstream analytics and avoids repeated type coercion.

## Recommended mapping

- Dates and timestamps: DATE, TIMESTAMPTZ
- Currency and quantity values: NUMERIC with explicit precision
- Codes: VARCHAR with a bounded length when the business domain is known
- Text metadata: TEXT when free-form or long-form
- Booleans: BOOLEAN for explicit business flags

## Rule

Prefer the smallest type that still supports the business semantics and future joins.

---
name: ods-database-design
description: Guidance for designing ODS tables that balance typed business logic with operational simplicity.
---

# ODS Database Design

## When to Use
Use this skill when designing or reviewing ODS tables that sit between staging and the NDS layer.

Trigger: “design a new ODS table”, “need to decide ODS vs stage schema”, “need a robust business-key and upsert strategy”.

## ODS vs Stage

| Aspect | Stage | ODS |
| --- | --- | --- |
| Purpose | Landing and lineage | Typed business-ready data |
| Grain | Source-specific and often wide | Conformed around business events |
| Typing | Mostly text and raw values | Strong data types and constraints |
| Keys | Minimal lineage keys | Stable business keys and surrogate keys |
| Update pattern | Full reload or append | Idempotent upsert and merge |

## Workflow
1. Identify the business grain and expected update cadence.
2. Choose business keys and surrogate keys.
3. Define typed columns, nullability, and constraints.
4. Add lineage and timestamp columns such as batch_id, created_at, and updated_at.
5. Implement idempotent UPSERT logic and rejection logging.
6. Validate that the ODS model supports downstream NDS and DDS needs.

- Reference: [Column type guidance](references/COLUMN-TYPES.md)
- Reference: [DDL patterns](references/DDL-PATTERNS.md)
- Reference: [Upsert pattern](references/UPSERT.md)

## Business Key Design Rules

| Scenario | Recommended rule |
| --- | --- |
| Trade transaction | Use year, month, hs_code, partner_code, flow_type, and source_system as the natural key. |
| FTA metadata | Use aptiad_no as the business key and preserve it as a unique ODS key. |
| Exchange rate | Use rate_date, base_currency, and quote_currency as the key. |

## Key Rules
- Prefer a UUID surrogate key for mutable operational tables when a stable natural key is not enough.
- Keep timestamps such as created_at and updated_at to support lineage and SCD-like behavior.
- Use execute_values for large upserts so that ODS loads remain fast and repeatable.
- Store rejected records with the batch and reason so failures are auditable.

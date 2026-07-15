---
description: Guidance for Power BI semantic modeling and enterprise data model design
applyTo: "**/*.{pbix,md,json,txt}"
---

# Power BI Data Modeling Guidance

## Purpose
Use this guidance when designing or reviewing a Power BI semantic model for analytics, reporting, or enterprise BI solutions.

## Core Modeling Principles

### 1. Prefer a star schema
- Use fact tables for measurable events and dimension tables for descriptive attributes.
- Keep dimensions simple, conformed, and reusable.
- Avoid unnecessary snowflake structures unless there is a strong business need.

### 2. Fact table design
- Facts should represent events such as sales, trade transactions, inventory movements, and exchange rates.
- Keep fact tables narrow and performance-oriented.
- Use surrogate keys where appropriate for consistency across sources.
- Avoid mixing incompatible grain levels in the same fact table.

### 3. Dimension table design
- Dimensions should describe the business context of facts.
- Maintain a clear grain for each dimension.
- Use role-playing dimensions carefully when the same logical dimension is used in multiple business contexts.

## Relationship Guidance

### 1:many relationships
- Preferred for most star-schema designs.
- The one-side table should be the dimension; the many-side table should be the fact table.

### Many:many relationships
- Use only when the business logic truly requires it.
- Prefer a bridge table over direct many-to-many relationships when possible.

### 1:1 relationships
- Use sparingly.
- Usually appropriate for a subtype or a tightly controlled lookup relationship.

## Storage Mode Recommendations

| Storage Mode | Best Use | Notes |
| --- | --- | --- |
| Import | Large, stable datasets needing high performance | Best default for business reporting |
| DirectQuery | Very large or frequently changing datasets | Consider latency and governance trade-offs |
| Composite | Mixed data sources and selective use cases | Useful when some tables are imported and others are direct query |
| Dual | Flexible hybrid scenarios | Can increase complexity and should be used intentionally |

## Date Table Design
- Create a dedicated date dimension with a continuous calendar range.
- Include columns such as year, quarter, month, week, day, and fiscal attributes.
- Use a proper date table rather than relying on ad hoc date columns.

## SCD Patterns

### SCD Type 1
- Overwrite old values with new values.
- Best for attributes that should reflect the latest state only.

### SCD Type 2
- Preserve history with effective and expiry dates or versioning.
- Best for slowly changing dimensions such as customer or product attributes.

## Bridge Tables and Role-Playing Dimensions
- Use bridge tables for many-to-many relationships that need a controlled semantic layer.
- Use role-playing dimensions for dimensions such as Date or Customer used in multiple roles.

## Performance Tips
- Reduce column count where possible.
- Use star schema and avoid unnecessary bidirectional filtering.
- Use summary tables or aggregations when appropriate.
- Keep measures simple and avoid over-complicating the model.

## Row-Level Security (RLS)
- Implement RLS when data access should be restricted by user or role.
- Prefer simple roles and clear security rules over highly complex logic.

## Governance and Testing Checklist
- Validate relationships and cardinality.
- Confirm grain consistency across fact tables.
- Verify measures and aggregations against known totals.
- Review security roles and data access rules.
- Test refresh behavior and performance with realistic data volumes.

## Anti-Patterns to Avoid
- Oversized flat tables with too many columns
- Many-to-many relationships without a bridge table
- Using DirectQuery for everything without performance planning
- Overusing calculated columns when measures would be better

## Example Snippets

### Power Query example
```powerquery
let
    Source = Table.FromRecords({
        [OrderDate = #date(2024,1,1), Sales = 100],
        [OrderDate = #date(2024,1,2), Sales = 150]
    })
in
    Source
```

### TMSL example
```json
{
  "name": "SalesModel",
  "compatibilityLevel": 1600,
  "model": {
    "culture": "en-US"
  }
}
```

### Python semantic-link example
```python
from semantic_link import pandas as pd
# Placeholder example for semantic model exploration or automation
```

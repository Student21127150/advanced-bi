# Star Schema Guidance

Use a star schema when possible:

- Fact tables should store measurable events.
- Dimension tables should describe context such as product, customer, time, and geography.
- Keep dimensions conformed and reusable across reports.

Avoid over-normalized designs that make reporting harder and relationships less transparent.

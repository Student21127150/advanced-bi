# Country Enrichment Reference

Country enrichment converts raw partner or exporter names into consistent business dimensions.

## Goals

- Resolve country names to a standard country code or canonical name.
- Fill region and continent attributes where possible.
- Normalize known aliases and spelling variants.
- Preserve unresolved values for later review.

## Rule of thumb

Use a resolver layer that can map names, ISO codes, and aliases to a common representation before the data reaches ODS.

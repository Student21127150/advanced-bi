---
description: Guidance for high-quality DAX in Power BI models
applyTo: "**/*.{pbix,dax,md,txt}"
---

# Power BI DAX Guidance

## Purpose
Use this guidance when authoring or reviewing DAX measures and calculated columns in Power BI.

## Core DAX Principles

### 1. Prefer VAR for readability and reuse
```dax
Sales Amount =
VAR BaseAmount = SUM('Sales'[SalesAmount])
RETURN
    IF(BaseAmount > 0, BaseAmount, BLANK())
```

### 2. Qualify column references carefully
- Use column references for columns, not measures.
- Avoid qualifying measures unnecessarily.
- Keep measures clear and context-aware.

### 3. Prefer DIVIDE over direct division
```dax
Margin % =
DIVIDE([Total Profit], [Total Sales], BLANK())
```

## Function Categories

### Aggregation functions
Use functions such as SUM, AVERAGE, MIN, MAX, COUNTROWS, and DISTINCTCOUNT.

### Filter and context functions
Use CALCULATE, FILTER, ALL, ALLEXCEPT, and VALUES intentionally.

### Time intelligence functions
Use DATEADD, DATESYTD, DATESMTD, PREVIOUSMONTH, SAMEPERIODLASTYEAR, and related functions carefully.

## Advanced Patterns

### RANKX
```dax
Sales Rank =
RANKX(ALL('Product'[ProductName]), [Total Sales],, DESC)
```

### Running total
```dax
Running Total =
CALCULATE(
    [Total Sales],
    FILTER(
        ALL('Date'[Date]),
        'Date'[Date] <= MAX('Date'[Date])
    )
)
```

### ABC analysis
Use a combination of cumulative percentage and thresholds to classify categories.

### Cohort and basket analysis
Use context-aware measures and supporting dimension tables to model customer or product journeys.

## Performance and Anti-Patterns
- Avoid overly complex nested CALCULATE expressions.
- Avoid unnecessary iterator functions on large tables.
- Prefer measures over calculated columns when the result depends on the current filter context.
- Avoid repeated expensive expressions inside repeated measures.

## Naming Conventions
- Use descriptive names for measures and columns.
- Keep measure names business-friendly and consistent.
- Use prefixes such as `m_`, `d_`, and `f_` where the team convention requires it.

## Debugging and Testing
- Test measures with small sample filters.
- Compare results against known totals.
- Use variable decomposition to isolate logic.
- Validate edge cases such as zero values and blanks.

## Documentation and Versioning
- Add comments for complex logic.
- Keep measure definitions consistent and reviewable.
- Document assumptions and dependencies for future maintainers.

## Example DAX Patterns

### Year-to-date sales
```dax
YTD Sales =
CALCULATE([Total Sales], DATESYTD('Date'[Date]))
```

### Previous month comparison
```dax
Prev Month Sales =
CALCULATE([Total Sales], PREVIOUSMONTH('Date'[Date]))
```

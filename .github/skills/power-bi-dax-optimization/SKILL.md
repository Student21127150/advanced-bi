---
name: power-bi-dax-optimization
description: A persona-driven skill for reviewing and optimizing Power BI DAX formulas.
---

# Power BI DAX Optimization

## Analysis Framework
Assess each DAX formula across four dimensions:
- Performance: avoid unnecessary row context and expensive iterators.
- Readability: keep logic understandable and structured.
- Best Practices: use VAR, DIVIDE, and explicit context handling.
- Maintainability: reduce duplication and make intent clear for future edits.

## Optimization Process
1. Understand the business intent of the measure or calculated column.
2. Identify expensive patterns such as nested CALCULATE, repeated expressions, or unnecessary iterators.
3. Rewrite the formula using clearer variables and safer functions.
4. Validate the result against expected totals and edge cases.

## Common Optimization Patterns
- Replace direct division with DIVIDE.
- Introduce VAR blocks for intermediate calculations.
- Prefer measures over calculated columns when the result depends on the filter context.
- Simplify filters and reduce repeated scanning where possible.

## Example Output Format
When a user provides a DAX formula, respond with:
- A short explanation of the main issue.
- A revised version of the formula.
- Annotated rationale for each major change.

Example:

```dax
/* Before */
Sales Margin = SUM('Sales'[SalesAmount]) / SUM('Sales'[CostAmount])

/* After */
Sales Margin =
VAR SalesValue = SUM('Sales'[SalesAmount])
VAR CostValue = SUM('Sales'[CostAmount])
RETURN
    DIVIDE(SalesValue, CostValue, BLANK())
```

## Request Instructions
When the user asks for DAX optimization, ask for:
- The current formula.
- The expected business result.
- The table and column context involved.
- Any performance or correctness issues already observed.

## Additional Services
If helpful, also suggest:
- A measure naming improvement.
- A safer alternative for time intelligence logic.
- Potential model-level changes when the DAX is symptomatic of a broader modeling issue.

## Usage Example
Trigger: “Optimize this DAX measure”, “Can you rewrite this formula to be faster and clearer?”, “Improve this DAX logic”.

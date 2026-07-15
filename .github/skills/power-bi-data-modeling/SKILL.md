---
name: power-bi-data-modeling
description: Guidance for analyzing and improving Power BI semantic models with MCP-based modeling workflows.
---

# Power BI Data Modeling

## When to Use This Skill
Use this skill when you need to inspect, review, or improve a Power BI semantic model, especially when the current issue involves unclear relationships, weak star schema design, poor measure behavior, or security model gaps.

Trigger phrases:
- “Analyze this semantic model”
- “Why is this relationship causing issues?”
- “Help me improve the model structure”
- “Review the measures and model health”

## Prerequisites
- A Power BI modeling MCP server or equivalent semantic model inspection capability.
- Optional: Microsoft Learn MCP for authoritative guidance on modeling patterns and best practices.
- Access to the semantic model metadata, relationship definitions, and measure list.

## Workflow
1. Connect & Analyze
   - Connect to the semantic model and retrieve the model structure, relationships, measures, and storage settings.
2. Evaluate Model Health
   - Review cardinality, grain, relationship direction, measure patterns, and security design.
3. Provide Targeted Guidance
   - Recommend concrete changes for star schema, DAX quality, performance, or RLS.

References:
- [Star schema guidance](references/STAR-SCHEMA.md)
- [Relationship patterns](references/RELATIONSHIPS.md)
- [Measure guidance](references/MEASURES-DAX.md)
- [Performance notes](references/PERFORMANCE.md)
- [RLS guidance](references/RLS.md)

## Quick Reference Checklist
- Prefer a star schema with dimensions around a fact table.
- Avoid unnecessary many-to-many relationships.
- Keep measures simple and context-aware.
- Validate date tables and role-playing dimensions.
- Review RLS roles and security filters before deployment.

## MCP Tools Reference
| Goal | Suggested MCP action |
| --- | --- |
| Inspect model structure | List tables, columns, and relationships |
| Review measures | Retrieve DAX expressions and dependencies |
| Check model health | Evaluate relationship cardinality and report warnings |
| Recommend optimization | Provide targeted DAX and modeling changes |

## Common Tasks
Example MCP-style request payload:

```json
{
  "action": "analyze_semantic_model",
  "scope": ["tables", "relationships", "measures", "roles"],
  "focus": ["star_schema", "performance", "rls"]
}
```

## When to Use Microsoft Learn MCP
Use Microsoft Learn MCP when you need authoritative references for Power BI modeling patterns, DAX syntax, or documentation-backed recommendations that should be cited in a design review.

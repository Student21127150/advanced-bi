---
description: Guidance for Power BI report and dashboard design
applyTo: "**/*.{pbix,md,json,txt}"
---

# Power BI Report Design Guidance

## Purpose
Use this guidance when designing dashboards, reports, and user experiences in Power BI.

## Information Architecture
- Organize reports around the user journey and key business questions.
- Use logical tabs, consistent navigation, and clear hierarchy.
- Prioritize the most important insight above the fold.

## Chart Selection Guidance

| Goal | Recommended chart |
| --- | --- |
| Compare values | Column chart, bar chart |
| Show composition | Donut chart, stacked bar |
| Show relationship | Scatter plot, bubble chart |
| Show distribution | Histogram, box plot |
| Show trend over time | Line chart |

## Layout and Navigation
- Use a simple layout with consistent spacing.
- Use bookmarks and buttons for guided navigation where helpful.
- Avoid cluttered pages with too many simultaneous visuals.

## Tooltips, Drillthrough, and Cross-Filtering
- Use tooltips to provide context without overwhelming the page.
- Use drillthrough for detailed analysis paths.
- Apply cross-filtering carefully to preserve user clarity.

## Visual Styling
- Use a consistent theme with readable typography and spacing.
- Ensure contrast and legibility for all users.
- Keep colors purposeful and aligned with business meaning.

## Responsive and Mobile Design
- Design for desktop first, but ensure layout remains usable on smaller screens.
- Avoid overly dense visuals on mobile layouts.
- Test interactions across different display sizes.

## Accessibility
- Provide sufficient contrast.
- Use clear labels and titles.
- Avoid relying on color alone to communicate meaning.
- Make visual hierarchy obvious.

## Conditional Formatting
- Use conditional formatting to highlight important values.
- Keep formatting rules simple and easy to interpret.
- Avoid excessive color variation.

## Custom Visual Governance
- Review custom visuals for performance and compatibility.
- Prefer supported visuals unless a custom visual clearly improves the user experience.

## QA and Testing Checklist
- Verify that the report answers the intended business questions.
- Ensure visuals are accurate and labels are clear.
- Test filtering, bookmarks, and drillthrough behavior.
- Confirm that the report remains readable at different screen sizes.

## Anti-Patterns to Avoid
- Too many charts on one page
- Inconsistent color usage
- No clear hierarchy or narrative
- Overly dense tables and poor spacing

## Design Specification Template
- Audience
- Business question
- Page purpose
- Key visuals
- Interaction requirements
- Accessibility expectations

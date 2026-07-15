# Business Rules Reference

Apply business rules in the stage-to-ODS step so that the ODS layer contains typed, conformed data.

## Typical rules

- Validate the required code fields such as hs_code, partner_code, and flow_type.
- Reject or quarantine rows with missing required values.
- Normalize statuses, scopes, and other categorical fields.
- Preserve late-arriving data markers when a source update arrives after the expected period.

## Recommendation

Keep the logic explicit and documented so it is easy to re-run and audit.

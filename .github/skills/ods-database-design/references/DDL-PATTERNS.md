# DDL Patterns Reference

Use consistent DDL patterns in ODS so tables are predictable and easy to maintain.

## Common patterns

- Add a surrogate UUID key when the business key is composite or not stable enough.
- Add created_at and updated_at columns to support auditing and incremental updates.
- Define unique constraints at the business-key level when appropriate.
- Add batch_id to every ODS table to tie rows back to the load batch.

## Example conventions

- ods.trade_transaction: typed, grain-based business table
- ods.fta: SCD Type 1 table with a unique business key
- ods.exchange_rate: typed exchange-rate table with a natural key on date and currency pair

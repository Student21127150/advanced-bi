CREATE SCHEMA IF NOT EXISTS dds;

CREATE OR REPLACE VIEW dds.dim_country_current AS
SELECT *
FROM dds.dim_country
WHERE is_current IS TRUE;

CREATE OR REPLACE VIEW dds.dim_product_current AS
SELECT *
FROM dds.dim_product
WHERE is_current IS TRUE;

CREATE OR REPLACE VIEW dds.dim_fta_current AS
SELECT *
FROM dds.dim_fta
WHERE is_current IS TRUE;

CREATE OR REPLACE VIEW dds.fact_trade_fta_bridge AS
SELECT
    ftt.trade_key,
    fta_key
FROM dds.fact_trade_transaction ftt
CROSS JOIN LATERAL UNNEST(ftt.fta_keys) AS u(fta_key);

CREATE OR REPLACE VIEW dds.fta_utilization_summary AS
WITH total AS (
    SELECT COUNT(*) AS total_trade_count
    FROM dds.fact_trade_transaction
)
SELECT
    fta.fta_key,
    fta.fta_name,
    fta.fta_code,
    COALESCE(COUNT(ftb.trade_key), 0) AS fta_trade_count,
    COALESCE(total.total_trade_count, 0) AS total_trade_count,
    CASE
        WHEN COALESCE(total.total_trade_count, 0) = 0 THEN 0
        ELSE ROUND(100.0 * COUNT(ftb.trade_key) / total.total_trade_count, 4)
    END AS utilization_rate
FROM dds.dim_fta_current fta
LEFT JOIN dds.fact_trade_fta_bridge ftb ON fta.fta_key = ftb.fta_key
CROSS JOIN total
GROUP BY
    fta.fta_key,
    fta.fta_name,
    fta.fta_code,
    total.total_trade_count;

CREATE SCHEMA IF NOT EXISTS cube;

CREATE OR REPLACE VIEW cube.v_monthly_fx_rate AS
SELECT DISTINCT ON (year, month)
    year,
    month,
    rate_date,
    vnd_per_usd
FROM (
    SELECT
        EXTRACT(YEAR FROM rate_date)::INT AS year,
        EXTRACT(MONTH FROM rate_date)::INT AS month,
        rate_date,
        vnd_per_usd
    FROM nds.exchange_rate
    WHERE base_currency = 'VND'
      AND quote_currency = 'USD'
) fx
ORDER BY year, month, rate_date DESC;

CREATE OR REPLACE VIEW cube.v_trade_vnd AS
SELECT
    tr.trade_id,
    tr.time_id,
    t.year,
    t.month,
    p.hs_code,
    p.hs_version,
    p.chapter_name,
    p.heading_name,
    p.product_name,
    c.country_code AS partner_code,
    c.country_name AS partner_name,
    tr.flow_type,
    tr.source_system,
    tr.value,
    tr.quantity,
    tr.unit,
    fx.vnd_per_usd,
    ROUND(tr.value * fx.vnd_per_usd, 2) AS trade_value_vnd
FROM nds.trade_transaction tr
JOIN nds.time t ON tr.time_id = t.time_id
JOIN nds.product p ON tr.product_key = p.product_key
JOIN nds.country c ON tr.partner_key = c.country_key
LEFT JOIN cube.v_monthly_fx_rate fx
    ON t.year = fx.year
   AND t.month = fx.month;

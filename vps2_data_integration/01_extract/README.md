# Extraction layer

This folder contains the initial extract modules for the ETL workflow.

## Contract

- Each script writes a CSV snapshot into the integration tmp folder.
- The output includes a batch_id and extracted_at column for lineage.
- The scripts read from the repository raw-data folder by default.

## Scripts

- extract_aptiad.py
- extract_trade_map.py
- extract_un_comtrade.py
- extract_fx_rates.py

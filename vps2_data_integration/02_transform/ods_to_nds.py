from __future__ import annotations

import sys
import uuid
from pathlib import Path
from typing import Optional

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))


def _batch_and(batch_id: Optional[uuid.UUID]) -> str:
    if batch_id is None:
        return ""
    return f" AND batch_id = '{str(batch_id)}'"


def build_sql(batch_id: Optional[uuid.UUID] = None) -> list[str]:
    batch_clause = _batch_and(batch_id)
    return [
        "INSERT INTO nds.country(country_code, country_name, continent, region) SELECT DISTINCT partner_code, partner_name, partner_continent, partner_region FROM ods.trade_transaction WHERE partner_code IS NOT NULL AND partner_code <> ''" + batch_clause,
        "INSERT INTO nds.product(hs_code, hs_version, chapter_name, heading_name, product_name) SELECT DISTINCT hs_code, 'HS2017', chapter_name, heading_name, product_name FROM ods.trade_transaction WHERE hs_code IS NOT NULL" + batch_clause,
        "INSERT INTO nds.time(time_id, year, quarter, month) SELECT DISTINCT year*100 + month AS time_id, year, ((month - 1) / 3) + 1 AS quarter, month FROM ods.trade_transaction WHERE year IS NOT NULL AND month IS NOT NULL" + batch_clause,
        "INSERT INTO nds.trade_transaction(trade_id, time_id, product_code, country_code, flow_type, value, quantity, unit, source_system) SELECT gen_random_uuid(), year*100 + month, hs_code, partner_code, flow_type, value, quantity, unit, source_system FROM ods.trade_transaction" + batch_clause,
    ]


def run(batch_id: Optional[uuid.UUID] = None) -> int:
    build_sql(batch_id=batch_id)
    return 0


if __name__ == "__main__":
    run()

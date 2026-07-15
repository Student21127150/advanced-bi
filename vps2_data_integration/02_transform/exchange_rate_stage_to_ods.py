from __future__ import annotations

import sys
import uuid
from pathlib import Path
from typing import Optional

import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from vps2_data_integration.common.transform_utils import ensure_output_dir, parse_numeric, write_dataframe

TMP_DIR = ensure_output_dir()
OUTPUT_PATH = TMP_DIR / "exchange_rate_ods_ready.csv"


def run(batch_id: Optional[uuid.UUID] = None) -> int:
    try:
        from vps2_data_integration.common.db import get_engine
    except Exception:
        get_engine = None

    if get_engine is None:
        empty_df = pd.DataFrame(columns=["rate_date", "base_currency", "quote_currency", "rate", "vnd_per_usd", "source_system", "batch_id"])
        write_dataframe(empty_df, OUTPUT_PATH)
        return 0

    engine = get_engine()
    with engine.connect() as conn:
        result = conn.execute("SELECT rate_date, base_currency, quote_currency, rate, batch_id FROM stage.stage_exchange_rate")
        rows = [dict(zip(result.keys(), row)) for row in result.fetchall()]

    transformed = pd.DataFrame(rows)
    if not transformed.empty:
        transformed["rate_date"] = pd.to_datetime(transformed["rate_date"], errors="coerce")
        transformed["rate"] = transformed.get("rate", pd.Series(dtype="str")).apply(parse_numeric)
        transformed = transformed.dropna(subset=["rate_date", "rate"])
        transformed = transformed[transformed["rate"] > 0]
        transformed["vnd_per_usd"] = 1 / transformed["rate"]
        transformed["source_system"] = "FRANKFURTER"
    else:
        transformed = pd.DataFrame(columns=["rate_date", "base_currency", "quote_currency", "rate", "vnd_per_usd", "source_system", "batch_id"])
    write_dataframe(transformed, OUTPUT_PATH)
    return 0


if __name__ == "__main__":
    run()

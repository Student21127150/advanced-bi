from __future__ import annotations

import sys
import uuid
from pathlib import Path
from typing import Optional

import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from vps2_data_integration.common.transform_utils import RAW_DATA_ROOT, build_batch_columns, ensure_output_dir, parse_numeric, write_dataframe

TMP_DIR = ensure_output_dir()
OUTPUT_PATH = TMP_DIR / "exchange_rate_transformed.csv"


def run(batch_id: Optional[uuid.UUID] = None) -> int:
    file_path = next(RAW_DATA_ROOT.glob("frankfurter/*.csv"), None)
    if file_path is None:
        empty_df = pd.DataFrame(columns=["rate_date", "base_currency", "quote_currency", "rate", "batch_id", "extracted_at"])
        write_dataframe(empty_df, OUTPUT_PATH)
        return 0

    raw_df = pd.read_csv(file_path, dtype=str, keep_default_na=False)
    transformed = raw_df.copy()
    transformed["rate_date"] = pd.to_datetime(transformed["rate_date"], errors="coerce")
    transformed = transformed.copy()
    transformed["base_currency"] = transformed.get("base_currency", pd.Series(dtype="str")).str.upper()
    transformed["quote_currency"] = transformed.get("quote_currency", pd.Series(dtype="str")).str.upper()
    transformed["rate"] = transformed.get("rate", pd.Series(dtype="str")).apply(parse_numeric)
    transformed = transformed.dropna(subset=["rate_date", "rate"])
    transformed = transformed[transformed["rate"] > 0]
    transformed["rate_date"] = transformed["rate_date"].dt.strftime("%Y-%m-%d")
    transformed = transformed.drop_duplicates(subset=["rate_date", "base_currency", "quote_currency"], keep="last")
    transformed = build_batch_columns(batch_id, transformed)
    write_dataframe(transformed, OUTPUT_PATH)
    return 0


if __name__ == "__main__":
    run()

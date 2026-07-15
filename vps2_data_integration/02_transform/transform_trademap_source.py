from __future__ import annotations

import csv
import sys
import uuid
from pathlib import Path
from typing import Optional

import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from vps2_data_integration.common.transform_utils import RAW_DATA_ROOT, build_batch_columns, ensure_output_dir, fix_mojibake, parse_numeric, write_dataframe

TMP_DIR = ensure_output_dir()
OUTPUT_PATH = TMP_DIR / "trademap_transformed.csv"


def transform_to_file(batch_id: Optional[uuid.UUID] = None, output_path: Optional[Path] = None) -> Path:
    output = output_path or OUTPUT_PATH
    files = sorted([path for path in RAW_DATA_ROOT.glob("trademap_*/**/*.csv") if path.is_file()])
    rows = []
    for file_path in files:
        df = pd.read_csv(file_path, dtype=str, keep_default_na=False)
        for _, row in df.iterrows():
            year = parse_numeric(row.get("year"))
            month = parse_numeric(row.get("month"))
            country = fix_mojibake(row.get("country") if "country" in row.index else row.get("importer_name"))
            if year is None or month is None or not country:
                continue
            rows.append({
                "country": country,
                "year": int(year),
                "month": int(month),
                "period": f"{int(year)}{int(month):02d}",
                "value_usd_k": parse_numeric(row.get("value_usd_k")),
                "source_file": file_path.name,
            })
    transformed = pd.DataFrame(rows)
    transformed = build_batch_columns(batch_id, transformed)
    write_dataframe(transformed, output)
    return output


def run(batch_id: Optional[uuid.UUID] = None) -> int:
    transform_to_file(batch_id=batch_id)
    return 0


if __name__ == "__main__":
    run()

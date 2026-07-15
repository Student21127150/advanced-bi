from __future__ import annotations

import json
import sys
import uuid
from pathlib import Path
from typing import Optional

import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from vps2_data_integration.common.transform_utils import RAW_DATA_ROOT, build_batch_columns, ensure_output_dir, normalize_text, write_dataframe

TMP_DIR = ensure_output_dir()
OUTPUT_PATH = TMP_DIR / "stage_text_transformed.csv"


def run(batch_id: Optional[uuid.UUID] = None) -> int:
    file_path = next(RAW_DATA_ROOT.glob("text_source/*.txt"), None)
    if file_path is None:
        empty_df = pd.DataFrame(columns=["flow_type", "year", "month", "goods_code", "value", "quantity", "batch_id", "extracted_at"])
        write_dataframe(empty_df, OUTPUT_PATH)
        return 0

    raw_lines = file_path.read_text(encoding="utf-16").splitlines()
    rows = []
    for line in raw_lines:
        if line.startswith("Export") or line.startswith("Import"):
            parts = [part.strip() for part in line.split("\t")]
            if len(parts) >= 4:
                flow_type = parts[0]
                year = int(parts[1]) if parts[1].isdigit() else None
                month = int(parts[2]) if parts[2].isdigit() else None
                goods_code = parts[3]
                values = [int(part) for part in parts[4:] if part.isdigit()]
                if values:
                    value = values[-1] * 1000
                    quantity = values[0] if len(values) > 1 else None
                    rows.append({"flow_type": flow_type, "year": year, "month": month, "goods_code": goods_code, "value": value, "quantity": quantity})
    transformed = pd.DataFrame(rows)
    transformed = build_batch_columns(batch_id, transformed)
    write_dataframe(transformed, OUTPUT_PATH)
    return 0


if __name__ == "__main__":
    run()

from __future__ import annotations

import sys
import uuid
from pathlib import Path
from typing import Optional

import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from vps2_data_integration.common.aptiad_columns import build_rename_map, parse_snapshot_date
from vps2_data_integration.common.transform_utils import RAW_DATA_ROOT, build_batch_columns, ensure_output_dir, normalize_text, write_dataframe

TMP_DIR = ensure_output_dir()
OUTPUT_PATH = TMP_DIR / "aptiad_transformed.csv"


def run(batch_id: Optional[uuid.UUID] = None) -> int:
    file_path = next(RAW_DATA_ROOT.glob("APTIAD_*.csv"), None)
    if file_path is None:
        empty_df = pd.DataFrame(columns=["aptiad_no", "title", "members_raw", "status", "scope", "agreement_type", "wto_notification", "source_file", "snapshot_date", "batch_id", "extracted_at"])
        write_dataframe(empty_df, OUTPUT_PATH)
        return 0

    raw_df = pd.read_csv(file_path, dtype=str, keep_default_na=False)
    rename_map = build_rename_map()
    transformed = raw_df.rename(columns=rename_map)
    transformed = transformed[[col for col in transform_columns() if col in transformed.columns]]
    for col in ["title", "members_raw", "status", "scope", "agreement_type", "wto_notification", "source_file"]:
        if col in transformed.columns:
            transformed[col] = transformed[col].apply(lambda value: normalize_text(value) or None)
    transformed["aptiad_no"] = pd.to_numeric(transformed.get("aptiad_no", pd.Series(dtype="float")), errors="coerce")
    transformed["snapshot_date"] = parse_snapshot_date(file_path)
    transformed = build_batch_columns(batch_id, transformed)
    write_dataframe(transformed, OUTPUT_PATH)
    return 0


def transform_columns() -> list[str]:
    return ["aptiad_no", "title", "members_raw", "status", "scope", "agreement_type", "wto_notification", "source_file"]


if __name__ == "__main__":
    run()

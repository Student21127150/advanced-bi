from __future__ import annotations

import sys
import uuid
from pathlib import Path
from typing import Optional

import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from vps2_data_integration.common.transform_utils import RAW_DATA_ROOT, build_batch_columns, ensure_output_dir, normalize_text, parse_numeric, write_dataframe

TMP_DIR = ensure_output_dir()
OUTPUT_PATH = TMP_DIR / "trade_transformed.csv"

REQUIRED_COLUMNS = [
    "typeCode",
    "freqCode",
    "reporterCode",
    "reporterISO",
    "reporterDesc",
    "flowCode",
    "flowDesc",
    "partnerCode",
    "partnerISO",
    "partnerDesc",
    "cmdCode",
    "cmdDesc",
    "qty",
    "qtyUnit",
    "cifvalue",
    "fobvalue",
    "primaryValue",
    "period",
]

COLUMN_RENAME_MAP = {
    "reporterISO": "reporter_iso",
    "reporterDesc": "reporter_desc",
    "partnerISO": "partner_iso",
    "partnerDesc": "partner_desc",
    "flowCode": "flow_code",
    "flowDesc": "flow_desc",
    "cmdCode": "cmd_code",
    "cmdDesc": "cmd_desc",
    "primaryValue": "primary_value",
    "cifvalue": "cif_value",
    "fobvalue": "fob_value",
}


def run(batch_id: Optional[uuid.UUID] = None) -> int:
    file_path = next(RAW_DATA_ROOT.glob("csv_source/*.csv"), None)
    if file_path is None:
        empty_df = pd.DataFrame(columns=["period", "cmd_code", "cmd_desc", "reporter_iso", "reporter_desc", "partner_iso", "partner_desc", "flow_code", "flow_desc", "primary_value", "cif_value", "fob_value", "net_wgt", "qty", "qty_unit", "mot_code", "mot_desc", "batch_id", "extracted_at"])
        write_dataframe(empty_df, OUTPUT_PATH)
        return 0

    raw_df = pd.read_csv(file_path, encoding="latin-1", dtype=str, keep_default_na=False)
    available = [column for column in REQUIRED_COLUMNS if column in raw_df.columns]
    transformed = raw_df[available].copy()
    transformed = transformed.rename(columns=COLUMN_RENAME_MAP)
    for column in ["period", "cmd_desc", "reporter_desc", "partner_desc", "flow_desc", "qtyUnit"]:
        if column in transformed.columns:
            transformed[column] = transformed[column].apply(lambda value: normalize_text(value) or None)
    for column in ["primary_value", "cif_value", "fob_value", "qty"]:
        if column in transformed.columns:
            transformed[column] = transformed[column].apply(parse_numeric)
    if "period" in transformed.columns:
        transformed["period"] = transformed["period"].astype(str)
    transformed["net_wgt"] = transformed.get("qty", pd.Series(dtype="float"))
    transformed["mot_code"] = None
    transformed["mot_desc"] = None
    transformed = build_batch_columns(batch_id, transformed)
    write_dataframe(transformed, OUTPUT_PATH)
    return 0


if __name__ == "__main__":
    run()

from __future__ import annotations

import sys
import uuid
from pathlib import Path
from typing import Optional

import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from vps2_data_integration.common.transform_utils import ensure_output_dir, normalize_text, parse_numeric, write_dataframe

TMP_DIR = ensure_output_dir()
OUTPUT_PATH = TMP_DIR / "fta_stage_to_ods_transformed.csv"

STATUS_MAP = {"in force": "IN_FORCE", "in force ": "IN_FORCE", "draft": "DRAFT"}
SCOPE_MAP = {"trade in goods": "TRADE_GOODS", "services": "SERVICES"}
PROVISION_COLUMNS = [
    "sps_tbt", "anti_dumping", "safeguard", "trade_facilitation", "gov_procurement",
    "competition_policy", "intellectual_property", "dispute_settlement",
    "movement_natural_persons", "sd_related", "labour", "human_rights", "gender",
    "health", "environment", "smes", "technical_cooperation", "transparency",
    "financial_services", "telecommunications", "ecommerce"
]


def apply_business_rules(df: pd.DataFrame) -> pd.DataFrame:
    transformed = df.copy()
    transformed["status"] = transformed.get("status", pd.Series(dtype="str")).str.strip().str.upper().map(STATUS_MAP).fillna(transformed.get("status", pd.Series(dtype="str")).str.strip().str.upper())
    transformed["scope"] = transformed.get("scope", pd.Series(dtype="str")).str.strip().str.lower().map(SCOPE_MAP).fillna(transformed.get("scope", pd.Series(dtype="str")).str.strip().str.upper())
    transformed["aptiad_no"] = pd.to_numeric(transformed.get("aptiad_no", pd.Series(dtype="float")), errors="coerce")
    transformed["is_upgraded"] = transformed.get("is_upgraded", pd.Series(dtype="str")).str.lower().isin(["true", "yes", "1"])
    transformed["member_countries"] = transformed.get("members_raw", pd.Series(dtype="str")).fillna("").str.split(";")
    for provision in PROVISION_COLUMNS:
        transformed[provision] = transformed.get(provision, pd.Series(dtype="bool")).astype(str).str.lower().isin(["true", "yes", "1"])
    transformed["source_system"] = "APTIAD"
    transformed["snapshot_date"] = transformed.get("snapshot_date")
    return transformed


def run(batch_id: Optional[uuid.UUID] = None) -> int:
    input_path = TMP_DIR / "fta_stage_extracted.csv"
    if not input_path.exists():
        empty_df = pd.DataFrame(columns=["aptiad_no", "status", "scope", "member_countries", "source_system", "snapshot_date", "batch_id", "extracted_at"])
        write_dataframe(empty_df, OUTPUT_PATH)
        return 0

    raw_df = pd.read_csv(input_path, dtype=str, keep_default_na=False)
    transformed = apply_business_rules(raw_df)
    transformed = build_batch_columns(batch_id, transformed)
    write_dataframe(transformed, OUTPUT_PATH)
    return 0


def build_batch_columns(batch_id: Optional[uuid.UUID], df: pd.DataFrame) -> pd.DataFrame:
    batch = batch_id if batch_id is not None else uuid.uuid4()
    enriched = df.copy()
    enriched["batch_id"] = str(batch)
    enriched["extracted_at"] = pd.Timestamp.utcnow().isoformat()
    return enriched


if __name__ == "__main__":
    run()

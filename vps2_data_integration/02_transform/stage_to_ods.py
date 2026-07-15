from __future__ import annotations

import sys
import uuid
from pathlib import Path
from typing import Optional

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from vps2_data_integration.common.country_resolver import ALPHA3_TO_META
from vps2_data_integration.common.transform_utils import RAW_DATA_ROOT, build_batch_columns, ensure_output_dir, parse_numeric, write_dataframe

TMP_DIR = ensure_output_dir()
OUTPUT_PATH = TMP_DIR / "stage_to_ods_transformed.csv"


def _keyword_map(hs_code: str, description: str) -> str | None:
    if not hs_code:
        text = (description or "").lower()
        if "animal" in text:
            return "0101"
        if "meat" in text:
            return "0201"
        if "fish" in text:
            return "0301"
    return hs_code


def infer_hs_code(description: str) -> str | None:
    if not description:
        return None
    fallback = _keyword_map("", description)
    if fallback:
        return fallback
    hs_lookup = pd.read_csv(RAW_DATA_ROOT / "harmonized-system.csv", dtype=str, keep_default_na=False)
    descriptions = hs_lookup["description"].fillna("").tolist()
    vectorizer = TfidfVectorizer(stop_words="english")
    matrix = vectorizer.fit_transform([description] + descriptions)
    similarity = cosine_similarity(matrix[0:1], matrix[1:])[0]
    best_idx = int(similarity.argmax())
    return hs_lookup.iloc[best_idx]["hscode"] if similarity[best_idx] > 0.05 else None


def detect_late_arriving(row: dict, watermark: Optional[dict]) -> bool:
    if not watermark:
        return False
    year = int(row.get("year") or 0)
    month = int(row.get("month") or 0)
    watermark_year = int(watermark.get("max_period_year") or 0)
    watermark_month = int(watermark.get("max_period_month") or 0)
    if year < watermark_year:
        return True
    if year == watermark_year and month < watermark_month:
        return True
    return False


def run(batch_id: Optional[uuid.UUID] = None) -> int:
    input_path = TMP_DIR / "trade_transformed.csv"
    if not input_path.exists():
        empty_df = pd.DataFrame(columns=["year", "month", "hs_code", "product_name", "partner_code", "partner_name", "partner_region", "partner_continent", "flow_type", "value", "quantity", "unit", "source_system", "is_late_arriving", "batch_id", "extracted_at"])
        write_dataframe(empty_df, OUTPUT_PATH)
        return 0

    raw_df = pd.read_csv(input_path, dtype=str, keep_default_na=False)
    transformed = raw_df.copy()
    transformed["hs_code"] = transformed.get("cmd_code", pd.Series(dtype="str")).fillna("")
    transformed["product_name"] = transformed.get("cmd_desc", pd.Series(dtype="str")).fillna("")
    transformed["partner_code"] = transformed.get("partner_iso", pd.Series(dtype="str")).fillna("")
    transformed["partner_name"] = transformed.get("partner_desc", pd.Series(dtype="str")).fillna("")
    transformed["flow_type"] = transformed.get("flow_code", pd.Series(dtype="str")).fillna("").str.startswith("1")
    transformed["value"] = transformed.get("primary_value", pd.Series(dtype="str")).apply(parse_numeric)
    transformed["quantity"] = transformed.get("qty", pd.Series(dtype="str")).apply(parse_numeric)
    transformed["unit"] = transformed.get("qtyUnit", pd.Series(dtype="str")).fillna("")
    transformed["source_system"] = "UN_COMTRADE"
    transformed["year"] = pd.to_numeric(transformed.get("period", pd.Series(dtype="str")).str.slice(0, 4), errors="coerce")
    transformed["month"] = pd.to_numeric(transformed.get("period", pd.Series(dtype="str")).str.slice(4, 6), errors="coerce")
    transformed["quarter"] = ((transformed["month"] - 1) // 3) + 1
    transformed["is_late_arriving"] = False

    for idx, row in transformed.iterrows():
        if not row.get("hs_code"):
            inferred = infer_hs_code(row.get("product_name") or "")
            transformed.at[idx, "hs_code"] = inferred or ""
        if row.get("partner_code"):
            meta = ALPHA3_TO_META.get(str(row.get("partner_code")).upper())
            if meta:
                transformed.at[idx, "partner_region"] = meta.get("region")
                transformed.at[idx, "partner_continent"] = meta.get("continent")
                transformed.at[idx, "partner_name"] = meta.get("name") or row.get("partner_name")
        if not row.get("partner_code"):
            transformed.at[idx, "partner_name"] = row.get("partner_name")

    transformed = build_batch_columns(batch_id, transformed)
    write_dataframe(transformed, OUTPUT_PATH)
    return 0


if __name__ == "__main__":
    run()

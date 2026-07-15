from __future__ import annotations

import os
import sys
import uuid
from pathlib import Path
from typing import Iterable, Optional

import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

RAW_DATA_ROOT = Path(os.getenv("RAW_DATA_PATH", REPO_ROOT / "vps1_data_sources" / "raw_data"))
TMP_DIR = REPO_ROOT / "vps2_data_integration" / "tmp"


def ensure_output_dir() -> Path:
    TMP_DIR.mkdir(parents=True, exist_ok=True)
    return TMP_DIR


def write_dataframe(df: pd.DataFrame, output_path: Path) -> None:
    ensure_output_dir()
    if output_path.exists() and output_path.stat().st_size > 0:
        df.to_csv(output_path, mode="a", header=False, index=False)
    else:
        df.to_csv(output_path, index=False)


def read_csv_chunks(file_path: Path) -> Iterable[pd.DataFrame]:
    yield from pd.read_csv(file_path, chunksize=1000, encoding="latin-1", dtype=str, keep_default_na=False)


def normalize_text(value: object) -> str:
    if value is None:
        return ""
    text = str(value).strip()
    return " ".join(text.split())


def parse_numeric(value: object) -> Optional[float]:
    if value is None:
        return None
    text = str(value).strip()
    if text in {"", "na", "nan", "none", "null"}:
        return None
    try:
        return float(text.replace(",", ""))
    except ValueError:
        return None


def sanitize_text(value: object) -> object:
    text = normalize_text(value)
    if text == "":
        return None
    return text


def fix_mojibake(value: object) -> str:
    text = str(value or "")
    replacements = {
        "\x99": "ô",
        "™": "™",
    }
    for source, target in replacements.items():
        text = text.replace(source, target)
    return text


def infer_snapshot_date(file_path: Path) -> Optional[str]:
    stem = file_path.stem
    if "_" in stem:
        stem = stem.split("_")[-1]
    if "." in stem:
        parts = stem.split(".")
        if len(parts) == 3 and all(part.isdigit() for part in parts):
            return "-".join([parts[2], parts[1], parts[0]])
    return None


def build_batch_columns(batch_id: Optional[uuid.UUID], df: pd.DataFrame) -> pd.DataFrame:
    batch = batch_id if batch_id is not None else uuid.uuid4()
    enriched = df.copy()
    enriched["batch_id"] = str(batch)
    enriched["extracted_at"] = pd.Timestamp.utcnow().isoformat()
    return enriched

from __future__ import annotations

import os
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterable, Optional

import pandas as pd


REPO_ROOT = Path(__file__).resolve().parents[2]
RAW_DATA_ROOT = Path(os.getenv("RAW_DATA_PATH", REPO_ROOT / "vps1_data_sources" / "raw_data"))
TMP_DIR = REPO_ROOT / "vps2_data_integration" / "tmp"


def get_raw_data_root() -> Path:
    return RAW_DATA_ROOT


def ensure_output_dir() -> Path:
    TMP_DIR.mkdir(parents=True, exist_ok=True)
    return TMP_DIR


def write_dataframe(df: pd.DataFrame, output_path: Path) -> None:
    ensure_output_dir()
    if output_path.exists() and output_path.stat().st_size > 0:
        df.to_csv(output_path, mode="a", header=False, index=False)
    else:
        df.to_csv(output_path, index=False)


def build_batch_columns(batch_id: Optional[uuid.UUID], df: pd.DataFrame) -> pd.DataFrame:
    batch = batch_id if batch_id is not None else uuid.uuid4()
    batch_str = str(batch)
    enriched = df.copy()
    enriched["batch_id"] = batch_str
    enriched["extracted_at"] = datetime.now(timezone.utc).isoformat()
    return enriched


def load_files_as_chunks(files: Iterable[Path], batch_id: Optional[uuid.UUID] = None) -> pd.DataFrame:
    chunks = []
    batch = batch_id if batch_id is not None else uuid.uuid4()
    batch_str = str(batch)

    for file_path in files:
        for chunk in pd.read_csv(file_path, chunksize=1000, dtype=str, keep_default_na=False):
            chunk = chunk.copy()
            chunk["__source_file__"] = file_path.name
            chunk["batch_id"] = batch_str
            chunk["extracted_at"] = datetime.now(timezone.utc).isoformat()
            chunks.append(chunk)

    if chunks:
        return pd.concat(chunks, ignore_index=True)

    return pd.DataFrame(columns=["__source_file__", "batch_id", "extracted_at"])

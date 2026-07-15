from __future__ import annotations

import sys
import uuid
from pathlib import Path
from typing import Optional

import pandas as pd


REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from vps2_data_integration.common.extract_utils import get_raw_data_root, load_files_as_chunks, write_dataframe

RAW_DATA_ROOT = get_raw_data_root()
TMP_DIR = REPO_ROOT / "vps2_data_integration" / "tmp"
OUTPUT_PATH = TMP_DIR / "trade_map_extracted.csv"


def _ensure_output_dir() -> None:
    TMP_DIR.mkdir(parents=True, exist_ok=True)


def run(batch_id: Optional[uuid.UUID] = None) -> int:
    files = sorted(
        [path for path in RAW_DATA_ROOT.glob("trade_map_*") if path.is_file()]
        + [path for path in RAW_DATA_ROOT.glob("TradeMap_*") if path.is_file()]
    )
    if not files:
        empty_df = pd.DataFrame(columns=["__source_file__", "batch_id", "extracted_at"])
        write_dataframe(empty_df, OUTPUT_PATH)
        return 0

    combined = load_files_as_chunks(files, batch_id=batch_id)
    write_dataframe(combined, OUTPUT_PATH)
    return 0


if __name__ == "__main__":
    run()

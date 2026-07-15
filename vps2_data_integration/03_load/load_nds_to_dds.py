from __future__ import annotations

import sys
import uuid
from pathlib import Path
from typing import Optional

import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from vps2_data_integration.common.db import get_engine


def run(batch_id: Optional[uuid.UUID] = None) -> int:
    batch = str(batch_id or uuid.uuid4())
    path = REPO_ROOT / "vps2_data_integration" / "tmp" / "trade_transformed.csv"
    if not path.exists():
        return 0

    df = pd.read_csv(path, dtype=str, keep_default_na=False)
    if df.empty:
        return 0

    df["batch_id"] = batch
    df["effective_from"] = pd.Timestamp.utcnow().strftime("%Y-%m-%d %H:%M:%S")
    df["effective_to"] = None
    df["is_current"] = True

    with get_engine() as engine:
        df.to_sql("trade_transactions_dds", engine, schema="dds", if_exists="append", index=False)

    return len(df)


if __name__ == "__main__":
    run()

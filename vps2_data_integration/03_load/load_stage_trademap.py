from __future__ import annotations

import importlib
import sys
import uuid
from pathlib import Path
from typing import Optional

import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))


def run(batch_id: Optional[uuid.UUID] = None) -> int:
    importlib.import_module("vps2_data_integration.02_transform.transform_trade_map_source")
    df = pd.read_csv(REPO_ROOT / "vps2_data_integration" / "tmp" / "trademap_transformed.csv", dtype=str, keep_default_na=False)
    if df.empty:
        return 0
    return 0


if __name__ == "__main__":
    run()

from __future__ import annotations

import importlib
import sys
import uuid
from pathlib import Path
from typing import Optional

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))


MODULES = [
    "vps2_data_integration.03_load.load_stage_aptiad",
    "vps2_data_integration.03_load.load_stage_csv",
    "vps2_data_integration.03_load.load_stage_trademap",
    "vps2_data_integration.03_load.load_stage_nso",
    "vps2_data_integration.03_load.load_stage_fx",
    "vps2_data_integration.03_load.load_ods_aptiad",
    "vps2_data_integration.03_load.load_ods_trade",
    "vps2_data_integration.03_load.load_ods_fx",
    "vps2_data_integration.03_load.load_nds_to_dds",
]


def run(batch_id: Optional[uuid.UUID] = None) -> list[int]:
    results = []
    for module_name in MODULES:
        module = importlib.import_module(module_name)
        results.append(module.run(batch_id=batch_id))
    return results


if __name__ == "__main__":
    run()

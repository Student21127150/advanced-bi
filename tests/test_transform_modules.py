from __future__ import annotations

import importlib
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))


def test_transform_modules_run_without_errors():
    module_names = [
        "vps2_data_integration.02_transform.transform_aptiad_source",
        "vps2_data_integration.02_transform.transform_csv_source",
        "vps2_data_integration.02_transform.transform_exchange_rate_source",
        "vps2_data_integration.02_transform.transform_text_source",
        "vps2_data_integration.02_transform.transform_trademap_source",
        "vps2_data_integration.02_transform.exchange_rate_stage_to_ods",
        "vps2_data_integration.02_transform.fta_stage_to_ods",
        "vps2_data_integration.02_transform.stage_to_ods",
    ]

    for module_name in module_names:
        module = importlib.import_module(module_name)
        result = module.run(batch_id=None)
        assert result == 0

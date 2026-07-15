from __future__ import annotations

import importlib
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))


def test_extractors_write_expected_output(tmp_path, monkeypatch):
    monkeypatch.setenv("RAW_DATA_PATH", str(REPO_ROOT / "vps1_data_sources" / "raw_data"))

    module_names = [
        "vps2_data_integration.01_extract.extract_aptiad",
        "vps2_data_integration.01_extract.extract_trade_map",
        "vps2_data_integration.01_extract.extract_un_comtrade",
        "vps2_data_integration.01_extract.extract_fx_rates",
    ]

    for module_name in module_names:
        module = importlib.import_module(module_name)
        result = module.run(batch_id=None)
        assert result == 0

    tmp_dir = REPO_ROOT / "vps2_data_integration" / "tmp"
    assert tmp_dir.exists()
    assert any(tmp_dir.glob("*_extracted.csv"))

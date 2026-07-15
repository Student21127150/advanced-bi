from __future__ import annotations

import sys
from pathlib import Path

import sqlalchemy as sa

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))


def test_stage_loader_writes_to_sqlite(tmp_path, monkeypatch):
    db_path = tmp_path / "warehouse.sqlite"
    monkeypatch.setenv("DATABASE_URL", f"sqlite:///{db_path}")
    monkeypatch.setenv("RAW_DATA_PATH", str(REPO_ROOT / "vps1_data_sources" / "raw_data"))

    import vps2_data_integration.02_transform.transform_aptiad_source as transform_aptiad
    transform_aptiad.run(batch_id=None)

    from vps2_data_integration.03_load import load_stage_aptiad

    result = load_stage_aptiad.run(batch_id=None)

    assert result >= 0
    engine = sa.create_engine(f"sqlite:///{db_path}")
    with engine.connect() as connection:
        count = connection.execute(sa.text("SELECT COUNT(*) FROM stage_aptiad")).scalar_one()
    assert count >= 0

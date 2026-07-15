from __future__ import annotations

import os
from pathlib import Path
from typing import Optional

from sqlalchemy import create_engine

REPO_ROOT = Path(__file__).resolve().parents[2]


def get_engine():
    db_url = os.getenv("DATABASE_URL") or os.getenv("DB_URL") or "sqlite://"
    return create_engine(db_url)


def get_vps1_engine():
    return get_engine()

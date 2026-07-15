from __future__ import annotations

from pathlib import Path
import re
from typing import Dict, List


COLUMN_RENAME_MAP = {
    "No.": "aptiad_no",
    "Title": "title",
    "Members": "members_raw",
    "Status": "status",
    "Scope": "scope",
    "Type": "agreement_type",
    "WTO Notification": "wto_notification",
    "Source File": "source_file",
}

STAGE_DATA_COLUMNS = [
    "aptiad_no",
    "title",
    "members_raw",
    "status",
    "scope",
    "agreement_type",
    "wto_notification",
    "source_file",
]

STAGE_LOAD_COLUMNS = STAGE_DATA_COLUMNS + ["snapshot_date", "batch_id", "extracted_at"]


def build_rename_map() -> Dict[str, str]:
    return dict(COLUMN_RENAME_MAP)


def parse_snapshot_date(path: Path) -> str | None:
    match = re.search(r"(\d{2})\.(\d{2})\.(\d{4})", path.name)
    if match:
        return f"{match.group(3)}-{match.group(2)}-{match.group(1)}"
    return None

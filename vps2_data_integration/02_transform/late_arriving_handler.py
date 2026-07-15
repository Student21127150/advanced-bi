from __future__ import annotations

import sys
import uuid
from pathlib import Path
from typing import Optional

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))


def build_sql(batch_id: Optional[uuid.UUID] = None) -> list[str]:
    batch_clause = "" if batch_id is None else f" AND batch_id = '{str(batch_id)}'"
    return [
        "UPDATE ods.trade_transaction SET is_late_arriving = FALSE WHERE is_late_arriving = TRUE" + batch_clause,
        "INSERT INTO public.reject_records(batch_id, process_type, source_table, reject_reason, row_data) SELECT CAST('{batch_id}' AS UUID), 2, 'ods.trade_transaction', 'late-arriving row still pending', to_jsonb(ods.trade_transaction) FROM ods.trade_transaction WHERE is_late_arriving = TRUE" + batch_clause,
    ]


def run(batch_id: Optional[uuid.UUID] = None) -> int:
    build_sql(batch_id=batch_id)
    return 0


if __name__ == "__main__":
    run()

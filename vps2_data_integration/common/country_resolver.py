from __future__ import annotations

from typing import Dict, Optional

ALPHA3_TO_META = {
    "VNM": {"name": "Viet Nam", "continent": "Asia", "region": "Southeast Asia"},
    "USA": {"name": "United States", "continent": "North America", "region": "North America"},
}

COUNTRY_ALIASES = {
    "viet nam": "VNM",
    "vietnam": "VNM",
    "united states": "USA",
    "usa": "USA",
}


def resolve_from_country_name(name: Optional[str]) -> Optional[str]:
    if not name:
        return None
    normalized = name.strip().lower()
    return COUNTRY_ALIASES.get(normalized)


def resolve_from_country_code(code: Optional[str]) -> Optional[Dict[str, str]]:
    if not code:
        return None
    return ALPHA3_TO_META.get(str(code).upper())

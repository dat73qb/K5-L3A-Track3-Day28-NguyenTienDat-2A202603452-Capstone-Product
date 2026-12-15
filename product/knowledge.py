"""Tri thức → lõi: tra điều khoản còn hiệu lực ở ngày giao (Ngày 17)."""
from __future__ import annotations

import re
from datetime import date

from logix.world import DATE_PATTERN


def _is_iso_date(day: str | None) -> bool:
    if not isinstance(day, str) or not re.match(DATE_PATTERN, day):
        return False
    try:
        date.fromisoformat(day)
        return True
    except ValueError:
        return False


def lookup(policies: list[dict], day: str | None) -> dict:
    """Trả điều khoản theo hợp đồng tri_thuc (docs/CONTRACTS.md)."""
    if not day:
        return {"policy_id": None, "abstain": True, "reason": "thiếu ngày giao"}
    if not _is_iso_date(day):
        return {"policy_id": None, "abstain": True, "reason": "ngày giao không đúng dạng ISO"}
    for p in policies:
        if p.get("source") != "policy_db":
            continue
        valid_from = p.get("valid_from")
        valid_to = p.get("valid_to")
        if valid_from <= day and (valid_to is None or day <= valid_to):
            return {**p, "abstain": False}
    return {"policy_id": None, "abstain": True, "reason": "không có điều khoản hiệu lực"}

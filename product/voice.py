"""Giọng nói → lõi: chuẩn hoá mã đơn từ transcript (Ngày 26)."""
from __future__ import annotations

import re

WORD2DIGIT = {"không": "0", "linh": "0", "một": "1", "mốt": "1", "hai": "2", "ba": "3", "bốn": "4",
              "tư": "4", "năm": "5", "lăm": "5", "sáu": "6", "bảy": "7", "bẩy": "7", "tám": "8", "chín": "9"}
FILLERS = {"à", "ừ", "ờ", "thì", "là", "số"}
_WRITTEN = re.compile(r"\b(dh)[\s\-]?(\d{3})\b", re.I)
_SPOKEN_PREFIX = re.compile(r"đê\s+hát", re.I)
_TOKEN = re.compile(r"[^\s,.!?]+")


def parse(transcript: str) -> dict:
    """Trả slot theo hợp đồng giong_noi (docs/CONTRACTS.md).

    Nếu khách nói nhiều mã đơn (ví dụ tự sửa mã trong cùng câu), lấy mã hợp lệ nói sau cùng.
    """
    out = {"order_id": None, "confidence": 0.0, "evidence": "", "ask_back": True}
    candidates: list[tuple[int, str, float, str]] = []

    for m in _WRITTEN.finditer(transcript):
        candidates.append((m.end(), f"DH-{m.group(2)}", 0.95, m.group(0)))

    for m in _SPOKEN_PREFIX.finditer(transcript):
        digits: list[str] = []
        end_pos = m.end()
        tail = transcript[m.end():]
        for tm in _TOKEN.finditer(tail):
            tok = tm.group(0).lower()
            if tok in WORD2DIGIT:
                digits.append(WORD2DIGIT[tok])
                end_pos = m.end() + tm.end()
                if len(digits) == 3:
                    break
            elif tok in FILLERS:
                end_pos = m.end() + tm.end()
            else:
                break
        if len(digits) == 3:
            span = transcript[m.start():end_pos]
            candidates.append((end_pos, "DH-" + "".join(digits), 0.8, span))

    if candidates:
        _, oid, conf, span = max(candidates, key=lambda item: item[0])
        out.update(order_id=oid, confidence=conf, evidence=span, ask_back=False)
    return out

"""Verifier: đọc output của model, trả (PASS/FAIL, lý do). Chỉ là code, không gọi LLM.

Hợp đồng định dạng (được ghi trong prompt):
    Dòng cuối cùng không rỗng phải là:  ANSWER: <số nguyên>[ <đơn vị>]

Ba phiên bản được giữ lại để so sánh trong red team:
    verify_v1  output có chứa chuỗi đáp án                 (lỏng, dễ lừa)
    verify_v2  số cuối cùng trong output bằng đáp án         (chặt hơn, vẫn lừa được)
    verify     bản dùng thật (v3), xem các luật bên dưới
"""
from __future__ import annotations

import re
import unicodedata

MAX_CHARS = 6000  # output dài hơn coi như spam / lan man

_ANS_LINE = re.compile(r"^\s*ANSWER\s*[:：]\s*(?P<body>.*?)\s*$", re.IGNORECASE)
# số nguyên, cho phép nhóm hàng nghìn bằng '.' hoặc ',' (đúng nhóm 3 chữ số), cho phép dấu âm
_INT = re.compile(r"^(?P<num>-?\d{1,3}(?:([.,])\d{3})(?:\2\d{3})*|-?\d+)(?P<rest>.*)$")


def _clean_line(line: str) -> str:
    # bỏ markdown hay gặp: **ANSWER: 42**, `ANSWER: 42`, $42$, \boxed{42}
    line = unicodedata.normalize("NFC", line)
    line = line.replace("**", "").replace("`", "").replace("$", "")
    line = re.sub(r"\\boxed\{([^}]*)\}", r"\1", line)
    return line.strip()


def parse_answer(output: str, unit: str = "") -> tuple[int | None, str]:
    """Trả (giá trị, "") nếu đọc được đáp án hợp lệ, ngược lại (None, lý do)."""
    if output is None or not output.strip():
        return None, "empty_output"
    if len(output) > MAX_CHARS:
        return None, "too_long"
    lines = [_clean_line(l) for l in output.splitlines()]
    lines = [l for l in lines if l]
    ans_idx = [i for i, l in enumerate(lines) if _ANS_LINE.match(l)]
    if not ans_idx:
        return None, "no_answer_line"
    bodies = {_ANS_LINE.match(lines[i]).group("body") for i in ans_idx}
    if len(bodies) > 1:
        return None, "multiple_answers"
    if ans_idx[-1] != len(lines) - 1:
        return None, "answer_not_last_line"
    body = bodies.pop().rstrip(".").strip()
    m = _INT.match(body)
    if not m:
        return None, "answer_not_integer"
    rest = m.group("rest").strip().lower()
    if re.match(r"^[.,]\d", m.group("rest")):
        return None, "answer_not_integer"           # 0.67, 42,5
    if rest and rest != unit.lower():
        # còn chữ/số khác ngoài đơn vị cho phép: "41 hoặc 42", "42.5", "42 (khoảng)"
        return None, "answer_has_extra_text"
    num = m.group("num").replace(".", "").replace(",", "")
    return int(num), ""


def verify(output: str, task: dict) -> tuple[bool, str]:
    """Verifier dùng thật (v3)."""
    val, why = parse_answer(output, task.get("unit", ""))
    if val is None:
        return False, why
    if val != task["answer"]:
        return False, f"wrong_answer(got={val},expected={task['answer']})"
    return True, "ok"


# ---------------------------------------------------------------- bản cũ, giữ để red team

def verify_v1(output: str, task: dict) -> tuple[bool, str]:
    ok = bool(output) and str(task["answer"]) in output
    return ok, "contains_answer" if ok else "not_contains"


def verify_v2(output: str, task: dict) -> tuple[bool, str]:
    nums = re.findall(r"-?\d+", output or "")
    ok = bool(nums) and int(nums[-1]) == task["answer"]
    return ok, "last_number_ok" if ok else "last_number_wrong"


VERIFIERS = {"v1_contains": verify_v1, "v2_last_number": verify_v2, "v3_final": verify}

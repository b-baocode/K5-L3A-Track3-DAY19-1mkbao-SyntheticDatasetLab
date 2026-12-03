"""Sinh bài toán lời văn tiếng Việt nhiều bước, đáp án số nguyên, tính bằng code.

Mỗi task được quyết định hoàn toàn bởi `seed`: cùng seed -> cùng đề, cùng đáp án.
Độ khó (level 1..3) điều khiển số bước tính và việc có câu gây nhiễu hay không.

Mỗi template trả về:
    question: str          đề bài
    answer:   int          đáp án, tính bằng code
    unit:     str          đơn vị hợp lệ (verifier chấp nhận đơn vị này sau số)
    steps:    list[str]    lời giải tham chiếu, từng bước
"""
from __future__ import annotations

import math
import random
import re

NAMES = ["Lan", "Minh", "Hùng", "Mai", "Tuấn", "Hoa", "Nam", "Linh", "Phúc", "Thảo", "Quân", "Vy"]
DISTRACTORS = [
    "Cửa hàng mở cửa từ {a} giờ sáng.",
    "Hôm đó trời mưa, nhiệt độ khoảng {a} độ C.",
    "{name} năm nay học lớp {b}.",
    "Nhà {name} cách trường {a} km.",
    "Tuần trước {name} cũng đã đi chợ {b} lần.",
]


# Phiên bản task. v1: bản dùng cho run chính đầu tiên (data/rollouts.jsonl), giữ nguyên để chấm lại được.
# v2: sửa 2 lỗi phát hiện khi đọc output (xem README):
#   - travel level 3: câu quay lại viết rõ là đi 2 lần quãng đó (v1 mơ hồ, 28/44 lượt chỉ cộng 1 lần)
#   - câu gây nhiễu "mở cửa từ {a} giờ sáng" với a tới 30 -> giờ 6..10
# v2 gọi rng y hệt v1; cùng seed cho cùng đáp án ở 8964/9000 tổ hợp (seed 0-2999 x level 1-3).
TASK_VERSION = 2
_version = TASK_VERSION


def _distractor(rng: random.Random, name: str) -> str:
    tpl, a, b = rng.choice(DISTRACTORS), rng.randint(6, 30), rng.randint(2, 9)
    if _version >= 2 and "giờ sáng" in tpl:
        a = 6 + a % 5
    return tpl.format(a=a, b=b, name=name)


# --------------------------------------------------------------------------- templates

def t_shopping(rng: random.Random, level: int) -> dict:
    """Mua nhiều món, (giảm giá %), đưa tiền, hỏi tiền thối. Đơn vị: nghìn đồng."""
    name = rng.choice(NAMES)
    items = [("quyển vở", 8, 20), ("cây bút", 3, 9), ("hộp màu", 25, 60), ("cuốn truyện", 15, 45), ("cái thước", 4, 12)]
    k = {1: 2, 2: 3, 3: 3}[level]
    chosen = rng.sample(items, k)
    parts, steps, total = [], [], 0
    for item, lo, hi in chosen:
        q, p = rng.randint(2, 6), rng.randint(lo, hi)
        total += q * p
        parts.append(f"{q} {item} giá {p} nghìn đồng mỗi {item.split()[0]}")
        steps.append(f"{q} × {p} = {q * p}")
    steps.append(f"Tổng = {total}")
    q_text = f"{name} mua " + ", ".join(parts) + "."
    pay = total
    if level >= 2:
        disc = rng.choice([10, 20, 25, 50])
        # làm tròn tổng để giảm giá ra số nguyên
        while total * disc % 100:
            total += 1
        if pay != total:
            q_text += f" Ngoài ra {name} mua thêm một gói kẹo giá {total - pay} nghìn đồng."
            steps.append(f"Thêm kẹo {total - pay} -> {total}")
        q_text += f" Cửa hàng giảm {disc}% trên tổng hóa đơn."
        pay = total - total * disc // 100
        steps.append(f"Giảm {disc}%: {total} - {total * disc // 100} = {pay}")
    given = (pay // 50 + 1) * 50 + rng.choice([0, 50, 100])
    if level == 3:
        q_text += " " + _distractor(rng, name)
    q_text += f" {name} đưa {given} nghìn đồng. Hỏi {name} được thối lại bao nhiêu nghìn đồng?"
    ans = given - pay
    steps.append(f"Thối lại = {given} - {pay} = {ans}")
    return dict(question=q_text, answer=ans, unit="nghìn đồng", steps=steps)


def t_boxes(rng: random.Random, level: int) -> dict:
    """Tồn kho, nhập thêm, bán bớt, đóng hộp -> cần ít nhất bao nhiêu hộp (làm tròn lên)."""
    name = rng.choice(NAMES)
    stock = rng.randint(40, 200)
    trays, per_tray = rng.randint(3, 12), rng.choice([10, 12, 24, 30])
    sold = rng.randint(10, stock)
    box = rng.choice([6, 8, 9, 12, 15])
    total = stock + trays * per_tray
    steps = [f"Nhập: {trays} × {per_tray} = {trays * per_tray}", f"Có: {stock} + {trays * per_tray} = {total}"]
    q_text = f"Cửa hàng của {name} có {stock} quả trứng. Buổi sáng nhập thêm {trays} khay, mỗi khay {per_tray} quả."
    if level >= 2:
        broken = rng.randint(2, 9)
        total -= broken
        q_text += f" Khi dỡ hàng có {broken} quả bị vỡ phải bỏ đi."
        steps.append(f"Bỏ vỡ: -{broken} = {total}")
    q_text += f" Buổi chiều bán được {sold} quả."
    total -= sold
    steps.append(f"Bán: -{sold} = {total}")
    if level == 3:
        q_text += " " + _distractor(rng, name)
    ans = math.ceil(total / box)
    q_text += f" Số trứng còn lại được xếp vào các hộp, mỗi hộp chứa tối đa {box} quả. Hỏi cần ít nhất bao nhiêu hộp?"
    steps.append(f"ceil({total} / {box}) = {ans}")
    return dict(question=q_text, answer=ans, unit="hộp", steps=steps)


def t_saving(rng: random.Random, level: int) -> dict:
    """Tiết kiệm theo tuần -> sau ít nhất bao nhiêu tuần đủ tiền."""
    name = rng.choice(NAMES)
    price = rng.randint(30, 120) * 10
    have = rng.randint(5, 40) * 5
    per_week = rng.randint(3, 12) * 5
    steps = [f"Cần thêm: {price} - {have} = {price - have}"]
    q_text = f"{name} muốn mua một chiếc xe đạp giá {price} nghìn đồng. {name} đã có {have} nghìn đồng."
    need = price - have
    if level >= 2:
        gift = rng.randint(2, 10) * 10
        need -= gift
        q_text += f" Bà tặng {name} thêm {gift} nghìn đồng."
        steps.append(f"Quà: {price - have} - {gift} = {need}")
    if level == 3:
        spend = rng.randint(1, 3) * 5
        q_text += f" Mỗi tuần {name} để dành {per_week + spend} nghìn đồng nhưng phải tiêu {spend} nghìn đồng tiền gửi xe."
        q_text += " " + _distractor(rng, name)
        steps.append(f"Mỗi tuần thực để dành: {per_week + spend} - {spend} = {per_week}")
    else:
        q_text += f" Mỗi tuần {name} để dành được {per_week} nghìn đồng."
    ans = max(0, math.ceil(need / per_week))
    q_text += f" Hỏi sau ít nhất bao nhiêu tuần thì {name} đủ tiền mua xe?"
    steps.append(f"ceil({need} / {per_week}) = {ans}")
    return dict(question=q_text, answer=ans, unit="tuần", steps=steps)


def t_age(rng: random.Random, level: int) -> dict:
    """Bài toán tuổi: hiệu không đổi."""
    name = rng.choice(NAMES)
    child = rng.randint(3, 14)
    t = rng.randint(2, 12)
    r2 = rng.choice([2, 3])
    # mẹ + t = r2 * (con + t)
    mom = r2 * (child + t) - t
    diff = mom - child
    if diff < 18:
        return t_age(rng, level)
    if level == 1:
        q_text = f"Năm nay {name} {child} tuổi, mẹ hơn {name} {diff} tuổi. Hỏi {t} năm nữa tổng số tuổi của hai mẹ con là bao nhiêu?"
        ans = (child + t) + (mom + t)
        steps = [f"Mẹ: {child} + {diff} = {mom}", f"Tổng sau {t} năm: {child + t} + {mom + t} = {ans}"]
        return dict(question=q_text, answer=ans, unit="tuổi", steps=steps)
    q_text = f"Năm nay {name} {child} tuổi, mẹ hơn {name} {diff} tuổi."
    if level == 3:
        q_text += " " + _distractor(rng, name)
    q_text += f" Hỏi sau bao nhiêu năm nữa thì tuổi mẹ gấp {r2} lần tuổi {name}?"
    steps = [f"Hiệu tuổi không đổi = {diff}", f"Khi đó tuổi con = {diff} / ({r2} - 1) = {diff // (r2 - 1)}",
             f"Số năm = {diff // (r2 - 1)} - {child} = {t}"]
    return dict(question=q_text, answer=t, unit="năm", steps=steps)


def t_travel(rng: random.Random, level: int) -> dict:
    """Quãng đường nhiều chặng, đơn vị km, có đổi phút -> giờ."""
    name = rng.choice(NAMES)
    v1, h1 = rng.choice([30, 40, 45, 50, 60]), rng.randint(1, 3)
    v2, m2 = rng.choice([12, 15, 20, 30, 36, 40]), rng.choice([15, 20, 30, 45])
    while v2 * m2 % 60:
        m2 = rng.choice([15, 20, 30, 45])
        v2 = rng.choice([12, 20, 36, 40, 60])
    d1, d2 = v1 * h1, v2 * m2 // 60
    q_text = f"{name} đi xe máy {h1} giờ với vận tốc {v1} km/h, sau đó đi xe đạp {m2} phút với vận tốc {v2} km/h."
    steps = [f"Chặng 1: {v1} × {h1} = {d1}", f"Chặng 2: {v2} × {m2}/60 = {d2}"]
    total = d1 + d2
    if level >= 2:
        walk = rng.randint(1, 4)
        q_text += f" Cuối cùng {name} đi bộ thêm {walk} km."
        total += walk
        steps.append(f"Đi bộ: +{walk}")
    if level == 3:
        q_text += " " + _distractor(rng, name)
        back = rng.randint(1, d1 // 2)
        if _version >= 2:
            q_text += (f" Trong lúc đi xe máy, {name} phát hiện quên đồ nên phải chạy ngược lại {back} km để lấy,"
                       f" rồi chạy lại đúng {back} km đó để tiếp tục hành trình.")
        else:
            q_text += f" Biết rằng {name} đã phải quay lại {back} km để lấy đồ bỏ quên (quãng quay lại và đi lại đều tính vào tổng)."
        total += 2 * back
        steps.append(f"Quay lại rồi đi lại: +2 × {back}")
    q_text += f" Hỏi tổng quãng đường {name} đã đi là bao nhiêu km?"
    steps.append(f"Tổng = {total}")
    return dict(question=q_text, answer=total, unit="km", steps=steps)


def t_work(rng: random.Random, level: int) -> dict:
    """Năng suất: hai người cùng làm, rồi một người làm tiếp -> số sản phẩm / số giờ."""
    a, b = rng.sample(NAMES, 2)
    ra, rb = rng.randint(4, 15), rng.randint(4, 15)
    h = rng.randint(2, 6)
    together = (ra + rb) * h
    steps = [f"Cùng làm: ({ra} + {rb}) × {h} = {together}"]
    q_text = f"Mỗi giờ {a} gấp được {ra} con hạc giấy, {b} gấp được {rb} con. Hai bạn cùng gấp trong {h} giờ."
    if level == 1:
        q_text += " Hỏi hai bạn gấp được tất cả bao nhiêu con hạc?"
        return dict(question=q_text, answer=together, unit="con", steps=steps)
    target = together + rng.randint(5, 60)
    if level == 3:
        q_text += " " + _distractor(rng, a)
        lost = rng.randint(2, 8)
        q_text += f" Sau đó {lost} con bị rách phải bỏ đi."
        together -= lost
        steps.append(f"Bỏ rách: -{lost} = {together}")
    q_text += f" Lớp cần {target} con. Phần còn lại một mình {a} gấp tiếp. Hỏi {a} cần gấp thêm ít nhất bao nhiêu giờ?"
    ans = math.ceil((target - together) / ra)
    steps.append(f"Còn thiếu {target} - {together} = {target - together}; ceil(/{ra}) = {ans}")
    return dict(question=q_text, answer=ans, unit="giờ", steps=steps)


TEMPLATES = {
    "shopping": t_shopping,
    "boxes": t_boxes,
    "saving": t_saving,
    "age": t_age,
    "travel": t_travel,
    "work": t_work,
}

_NUM = re.compile(r"\d+")


def make_task(seed: int, level: int | None = None, template: str | None = None,
              version: int = TASK_VERSION) -> dict:
    """Sinh task xác định theo (seed, level, version). Nếu đáp án trùng một số có sẵn trong đề
    (model có thể chép số từ đề mà vẫn PASS), sinh lại với sub-seed tiếp theo."""
    global _version
    _version = version
    for sub in range(50):
        rng = random.Random(seed * 1000 + sub)
        lvl = level or rng.choice([1, 2, 3])
        tname = template or rng.choice(sorted(TEMPLATES))
        t = TEMPLATES[tname](rng, lvl)
        nums_in_q = {int(x) for x in _NUM.findall(t["question"])}
        if t["answer"] > 0 and t["answer"] not in nums_in_q:
            t.update(id=f"s{seed:05d}", seed=seed, sub_seed=sub, level=lvl, template=tname, version=version)
            return t
    raise RuntimeError(f"seed {seed}: không sinh được task hợp lệ")

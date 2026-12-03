"""Kiểm tay do NGƯỜI làm, chấm mù (không thấy đáp án code, không thấy verdict verifier).

Bước 1:  python audit_human.py make     -> results/audit_human.md (phiếu để điền)
                                         results/audit_human_key.json (đáp án + verdict, ĐỪNG mở trước khi chấm)
Bước 2:  mở results/audit_human.md, với mỗi mẫu điền 3 dòng:
            TỰ GIẢI:     đáp số bạn tự tính từ đề (số nguyên)
            MODEL ĐÚNG:  có / không   (đáp số CUỐI CÙNG model đưa ra có đúng không)
            LẬP LUẬN:    đúng / sai / bỏ qua   (các bước của model có hợp lý không)
         GHI CHÚ: tuỳ ý.
Bước 3:  python audit_human.py score    -> results/audit_human_result.md

Đo 3 thứ:
  1. đáp án tính bằng code có đúng không       (TỰ GIẢI so với đáp án code)
  2. verifier có khớp người không               (MODEL ĐÚNG so với PASS/FAIL)
  3. ca "đúng đáp số, sai lập luận" lọt qua     (PASS nhưng LẬP LUẬN: sai)
"""
from __future__ import annotations

import json
import random
import re
import sys
import unicodedata
from pathlib import Path

from env.tasks import make_task
from env.verifier import verify

SRC = "data/rollouts.jsonl"
SHEET = Path("results/audit_human.md")
KEY = Path("results/audit_human_key.json")
N, SEED = 30, 2026


def make():
    if SHEET.exists() and re.search(r"TỰ GIẢI:[ \t]*\S", SHEET.read_text(encoding="utf-8")):
        sys.exit(f"{SHEET} đã có câu trả lời, không ghi đè. Xoá file nếu muốn tạo lại.")
    rows = [json.loads(l) for l in Path(SRC).read_text(encoding="utf-8").splitlines() if l.strip()]
    graded = []
    for r in rows:
        t = make_task(r["seed"], level=r.get("level_arg"), version=r.get("task_version", 1))
        if (t["template"], t["level"], t["version"]) == ("travel", 3, 1):
            continue  # task mơ hồ đã loại khỏi dataset
        ok, why = verify(r["output"], t)
        graded.append((r, t, ok, why))
    rng = random.Random(SEED)
    P = [g for g in graded if g[2]]
    F = [g for g in graded if not g[2]]
    pick = rng.sample(P, N // 2) + rng.sample(F, N - N // 2)
    rng.shuffle(pick)  # trộn để không đoán được PASS/FAIL theo thứ tự

    out = ["# Phiếu kiểm tay (chấm mù)", "",
           f"{N} lượt lấy ngẫu nhiên từ `{SRC}` (seed {SEED}), một nửa verifier cho PASS, một nửa FAIL, đã trộn thứ tự.",
           "Không mở `audit_human_key.json` trước khi chấm xong.", "",
           "Với mỗi mẫu, điền sau dấu hai chấm:",
           "- **TỰ GIẢI:** đáp số bạn tự tính từ đề (số nguyên)",
           "- **MODEL ĐÚNG:** `có` / `không`: đáp số cuối cùng của model có đúng không",
           "- **LẬP LUẬN:** `đúng` / `sai` / `bỏ qua`: các bước của model có hợp lý không",
           "- **GHI CHÚ:** tuỳ ý", "",
           "Xong thì chạy `python audit_human.py score`.", ""]
    key = []
    for i, (r, t, ok, why) in enumerate(pick, 1):
        out += [f"---", "", f"## Mẫu {i:02d}", "", f"**Đề:** {t['question']}", "", "**Model trả lời:**", "",
                "```text", r["output"].strip(), "```", "",
                "TỰ GIẢI: ", "MODEL ĐÚNG: ", "LẬP LUẬN: ", "GHI CHÚ: ", ""]
        key.append({"mau": i, "task_id": r["task_id"], "sample": r["sample"], "answer": t["answer"],
                    "verifier_pass": ok, "verifier_reason": why})
    SHEET.parent.mkdir(exist_ok=True)
    SHEET.write_text("\n".join(out), encoding="utf-8")
    KEY.write_text(json.dumps(key, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"-> {SHEET} ({N} mẫu), đáp án ở {KEY}")


def _norm(s: str) -> str:
    s = unicodedata.normalize("NFC", s).strip().lower().strip("`*. ")
    return s


def score():
    text = unicodedata.normalize("NFC", SHEET.read_text(encoding="utf-8"))
    key = {k["mau"]: k for k in json.loads(KEY.read_text(encoding="utf-8"))}
    blocks = re.split(r"^## Mẫu (\d+)\s*$", text, flags=re.M)
    ans = {}
    for i in range(1, len(blocks), 2):
        b = blocks[i + 1]
        f = lambda name: (re.search(rf"^{name}:[ \t]*(.*)$", b, re.M) or [None, ""])[1]
        ans[int(blocks[i])] = {"tu_giai": _norm(f("TỰ GIẢI")), "dung": _norm(f("MODEL ĐÚNG")),
                               "lap_luan": _norm(f("LẬP LUẬN")), "ghi_chu": f("GHI CHÚ").strip()}

    rows, done = [], 0
    agree_ans = agree_ver = n_ver = pass_bad = 0
    for m, k in sorted(key.items()):
        a = ans.get(m, {})
        if not a.get("dung"):
            rows.append(f"| {m:02d} | {k['task_id']}#{k['sample']} | | | | chưa chấm |")
            continue
        done += 1
        human_ok = a["dung"] in ("có", "co", "yes", "y", "đúng", "dung")
        try:
            tg = int(a["tu_giai"].replace(".", "").replace(",", ""))
        except ValueError:
            tg = None
        ans_match = tg == k["answer"]
        agree_ans += ans_match
        n_ver += 1
        agree_ver += human_ok == k["verifier_pass"]
        bad_reason = k["verifier_pass"] and a["lap_luan"] in ("sai", "sai.")
        pass_bad += bad_reason
        flag = []
        if not ans_match:
            flag.append(f"**tự giải {a['tu_giai'] or '?'} ≠ code {k['answer']}**")
        if human_ok != k["verifier_pass"]:
            flag.append("**người và verifier lệch**")
        if bad_reason:
            flag.append("**PASS nhưng lập luận sai**")
        rows.append(f"| {m:02d} | {k['task_id']}#{k['sample']} | {'PASS' if k['verifier_pass'] else 'FAIL'} "
                    f"({k['verifier_reason'].split('(')[0]}) | {'có' if human_ok else 'không'} | {a['lap_luan']} | "
                    f"{'; '.join(flag) or 'khớp'} {a['ghi_chu']} |")
    md = ["# Kết quả kiểm tay (người chấm mù)", "",
          f"- Đã chấm: {done}/{len(key)}",
          f"- Đáp án code khớp với người tự giải: {agree_ans}/{done}",
          f"- Verifier khớp với người (MODEL ĐÚNG ↔ PASS/FAIL): {agree_ver}/{n_ver}",
          f"- PASS nhưng người đánh giá lập luận sai: {pass_bad}", "",
          "| Mẫu | lượt | verifier | người: model đúng? | lập luận | ghi chú |", "|---|---|---|---|---|---|"] + rows
    out = Path("results/audit_human_result.md")
    out.write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md[:6]))
    print(f"-> {out}")


if __name__ == "__main__":
    {"make": make, "score": score}[sys.argv[1] if len(sys.argv) > 1 else "make"]()

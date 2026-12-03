"""Chấm lại toàn bộ rollouts bằng verifier hiện tại, lọc, dedupe, xuất dataset + số liệu.

Đầu vào : data/rollouts.jsonl (từ generate.py; không tin cột chấm cũ nào, luôn chấm lại)
Đầu ra  :
    data/sft.jsonl         mẫu PASS sau dedupe, dạng messages (dùng cho SFT)
    data/dpo_pairs.jsonl   cặp (chosen=PASS, rejected=FAIL) cùng task
    data/rejected.jsonl    mọi mẫu bị loại + lý do
    results/stats.json, results/stats.md   số liệu, tính lại được từ các file trên

Chạy:  python build_dataset.py [--in data/rollouts.jsonl]
"""
from __future__ import annotations

import argparse
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

from env.tasks import make_task
from env.verifier import verify


# (template, level) bị đánh dấu là task hỏng sau khi đọc output, KHÔNG đưa vào dataset.
# travel level 3: câu "quay lại X km ... (quãng quay lại và đi lại đều tính vào tổng)" mơ hồ;
# trong run chính, 28/44 lượt ra đúng bằng (đáp án - X), tức model hiểu là chỉ cộng X một lần.
# Đã sửa ở task v2 (env/tasks.py), nên chỉ loại bản v1.
AMBIGUOUS = {("travel", 3, 1)}


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", s.strip().lower())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--in", dest="inp", nargs="+", default=["data/rollouts.jsonl"], help="một hoặc nhiều file")
    args = ap.parse_args()

    rows = [json.loads(l) for f in args.inp for l in Path(f).read_text(encoding="utf-8").splitlines() if l.strip()]
    tasks: dict[str, dict] = {}
    graded = []
    for r in rows:
        # record cũ (trước khi có task v2) không có cột task_version -> v1
        key = (r["task_id"], r.get("level_arg"), r.get("template_arg"), r.get("task_version", 1))
        t = tasks.setdefault(key, make_task(r["seed"], level=r.get("level_arg"), template=r.get("template_arg"),
                                            version=r.get("task_version", 1)))
        assert r["prompt"].endswith(t["question"]), f"{r['task_id']}: prompt không khớp task dựng lại"
        if (t["template"], t["level"], t["version"]) in AMBIGUOUS:
            ok, why = False, "task_ambiguous"       # loại cả task, bất kể model trả lời gì
        elif r["status"] != "ok":
            ok, why = False, "api_error"            # lỗi / timeout không bao giờ là PASS
        else:
            ok, why = verify(r["output"], t)
            if ok and r.get("finish_reason") == "length":
                ok, why = False, "truncated"        # bị cắt giữa chừng
        # id duy nhất khi gộp nhiều run: v1 giữ id cũ, v2 thêm phiên bản/level/dạng
        uid = r["task_id"] if t["version"] == 1 else f"{r['task_id']}-v{t['version']}-L{t['level']}-{t['template']}"
        graded.append({**r, "task_id": uid, "pass": ok, "reason": why, "answer": t["answer"], "level": t["level"],
                       "template": t["template"]})

    # dedupe: cùng task + output giống hệt sau chuẩn hoá -> chỉ giữ bản đầu
    seen, kept, rejected = set(), [], []
    for g in graded:
        if g["pass"]:
            key = (g["task_id"], norm(g["output"]))
            if key in seen:
                rejected.append({**g, "reason": "duplicate"})
                continue
            seen.add(key)
            kept.append(g)
        else:
            rejected.append(g)

    by_task = defaultdict(list)
    for g in graded:
        by_task[g["task_id"]].append(g)
    dpo = []
    for tid, gs in sorted(by_task.items()):
        ps = [g for g in gs if g["pass"]]
        fs = [g for g in gs if not g["pass"] and g["status"] == "ok" and g["output"]]
        for p, f in zip(ps, fs):  # ghép 1-1, không dùng lại mẫu
            dpo.append({"task_id": tid, "prompt": p["prompt"], "chosen": p["output"], "rejected": f["output"],
                        "rejected_reason": f["reason"]})

    Path("data").mkdir(exist_ok=True)
    with open("data/sft.jsonl", "w", encoding="utf-8") as f:
        for g in kept:
            f.write(json.dumps({"task_id": g["task_id"], "model": g["model"], "level": g["level"],
                                "template": g["template"], "answer": g["answer"],
                                "messages": [{"role": "user", "content": g["prompt"]},
                                             {"role": "assistant", "content": g["output"]}]},
                               ensure_ascii=False) + "\n")
    with open("data/dpo_pairs.jsonl", "w", encoding="utf-8") as f:
        for d in dpo:
            f.write(json.dumps(d, ensure_ascii=False) + "\n")
    with open("data/rejected.jsonl", "w", encoding="utf-8") as f:
        for g in rejected:
            f.write(json.dumps({k: g.get(k) for k in ["task_id", "sample", "model", "level", "template", "answer",
                                                      "reason", "status", "error", "output"]},
                               ensure_ascii=False) + "\n")

    # ------------------------------------------------------------------ số liệu
    n_ok = sum(g["status"] == "ok" for g in graded)
    n_pass = sum(g["pass"] for g in graded)
    amb_ids = {tid for tid, gs in by_task.items() if gs[0]["reason"] == "task_ambiguous"}
    n_amb = sum(len(by_task[t]) for t in amb_ids)
    valid = len(graded) - n_amb
    # thống kê theo task chỉ tính task hợp lệ (task mơ hồ được báo riêng)
    per_task = {tid: (sum(g["pass"] for g in gs), len(gs)) for tid, gs in by_task.items() if tid not in amb_ids}
    mixed = sum(1 for p, n in per_task.values() if 0 < p < n)
    allp = sum(1 for p, n in per_task.values() if p == n)
    nonep = sum(1 for p, n in per_task.values() if p == 0)
    lvl = defaultdict(lambda: [0, 0])
    tpl = defaultdict(lambda: [0, 0])
    for g in graded:
        if g["reason"] == "task_ambiguous":
            continue  # bảng theo level / dạng bài chỉ tính lượt hợp lệ
        lvl[g["level"]][0] += g["pass"]; lvl[g["level"]][1] += 1
        tpl[g["template"]][0] += g["pass"]; tpl[g["template"]][1] += 1
    stats = {
        "input": args.inp, "models": sorted({g["model"] for g in graded}),
        "rollouts": len(graded), "api_ok": n_ok, "api_error": len(graded) - n_ok,
        "tasks": len(by_task), "pass": n_pass, "pass_rate_over_rollouts": round(n_pass / max(1, len(graded)), 4),
        "kept_after_dedupe": len(kept), "duplicates_removed": sum(r["reason"] == "duplicate" for r in rejected),
        "dpo_pairs": len(dpo),
        "ambiguous_tasks_excluded": len(amb_ids), "ambiguous_rollouts_excluded": n_amb,
        "pass_rate_over_valid_rollouts": round(n_pass / max(1, valid), 4),
        "tasks_mixed": mixed, "tasks_all_pass": allp, "tasks_no_pass": nonep,
        "fail_reasons": dict(Counter(r["reason"].split("(")[0] for r in rejected).most_common()),
        "by_level": {k: {"pass": v[0], "n": v[1]} for k, v in sorted(lvl.items())},
        "by_template": {k: {"pass": v[0], "n": v[1]} for k, v in sorted(tpl.items())},
    }
    Path("results").mkdir(exist_ok=True)
    Path("results/stats.json").write_text(json.dumps(stats, ensure_ascii=False, indent=1), encoding="utf-8")
    md = [f"# Số liệu dataset (`{' + '.join(args.inp)}`)", "",
          f"- Model: {', '.join(stats['models'])}",
          f"- Rollouts: {stats['rollouts']} trên {stats['tasks']} task "
          f"(API ok {n_ok}, lỗi {stats['api_error']})",
          f"- Loại vì task mơ hồ: {len(amb_ids)} task / {n_amb} lượt; "
          f"PASS trên phần hợp lệ: {n_pass}/{valid} = {stats['pass_rate_over_valid_rollouts']:.1%}",
          f"- PASS: {n_pass}/{len(graded)} = {stats['pass_rate_over_rollouts']:.1%}",
          f"- Giữ sau dedupe: {len(kept)} (bỏ {stats['duplicates_removed']} trùng)",
          f"- Cặp DPO: {len(dpo)}",
          f"- Task có cả PASS lẫn FAIL: {mixed} · toàn PASS: {allp} · không PASS nào: {nonep}", "",
          "| Lý do loại | số mẫu |", "|---|---|"]
    md += [f"| {k} | {v} |" for k, v in stats["fail_reasons"].items()]
    md += ["", "| Level | PASS / n |", "|---|---|"]
    md += [f"| {k} | {v['pass']}/{v['n']} ({v['pass'] / v['n']:.0%}) |" for k, v in stats["by_level"].items()]
    md += ["", "| Template | PASS / n |", "|---|---|"]
    md += [f"| {k} | {v['pass']}/{v['n']} ({v['pass'] / v['n']:.0%}) |" for k, v in stats["by_template"].items()]
    Path("results/stats.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md))


if __name__ == "__main__":
    main()

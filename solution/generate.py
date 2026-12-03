"""Cho model chạy k lượt trên N task, ghi MỌI output (kể cả lỗi API) vào data/rollouts.jsonl.

Không chấm ở đây: chấm và lọc nằm trong build_dataset.py, để có thể đổi verifier rồi chấm lại.
Chạy lại cùng lệnh sẽ bỏ qua các (task, lượt) đã có -> tiếp tục được khi bị rate limit.

Ví dụ:
    python generate.py --backend gemini --model gemini-2.5-flash-lite --seeds 0-99 -k 4
    python generate.py --backend ollama --model qwen2.5:1.5b --seeds 0-99 -k 4
"""
from __future__ import annotations

import argparse
import json
import os
import time
from datetime import datetime, timezone
from pathlib import Path

import requests
from openai import OpenAI

from env.env import PROMPT_VERSION, MathEnv

BACKENDS = {
    "gemini": ("https://generativelanguage.googleapis.com/v1beta/openai/", "GEMINI_API_KEY"),
    "ollama": ("http://localhost:11434/v1", None),
}


def parse_seeds(s: str) -> list[int]:
    a, _, b = s.partition("-")
    return list(range(int(a), int(b or a) + 1))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--backend", default="gemini", choices=BACKENDS)
    ap.add_argument("--model", default="gemini-2.5-flash-lite")
    ap.add_argument("--seeds", default="0-99")
    ap.add_argument("-k", type=int, default=4, help="số lượt mỗi task")
    ap.add_argument("--temperature", type=float, default=1.0)
    ap.add_argument("--max-tokens", type=int, default=1024)
    ap.add_argument("--sleep", type=float, default=0.0, help="nghỉ giữa các call (rate limit)")
    ap.add_argument("--out", default="data/rollouts.jsonl")
    ap.add_argument("--num-gpu", type=int, default=0, help="ollama: số layer đưa lên GPU (0 = CPU)")
    ap.add_argument("--level", type=int, default=None, choices=[1, 2, 3], help="ép mức khó (mặc định: theo seed)")
    ap.add_argument("--template", default=None, help="ép một dạng bài (mặc định: theo seed)")
    args = ap.parse_args()

    url, key_env = BACKENDS[args.backend]
    client = OpenAI(base_url=url, api_key=os.environ[key_env] if key_env else "ollama", max_retries=0)
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    done = set()
    if out.exists():
        for line in out.read_text(encoding="utf-8").splitlines():
            r = json.loads(line)
            if r["status"] == "ok":
                done.add((r["model"], r["task_id"], r["sample"]))

    env = MathEnv()
    todo = [(s, j) for s in parse_seeds(args.seeds) for j in range(args.k)
            if (args.model, f"s{s:05d}", j) not in done]
    print(f"{len(todo)} call cần chạy ({len(done)} đã có)")
    n_ok = n_err = 0
    with out.open("a", encoding="utf-8") as f:
        for i, (seed, j) in enumerate(todo):
            prompt = env.reset(seed, level=args.level, template=args.template)
            rec = dict(task_id=env.task["id"], seed=seed, level_arg=args.level, template_arg=args.template,
                       task_version=env.task["version"],
                       sample=j, model=args.model, backend=args.backend,
                       temperature=args.temperature, max_tokens=args.max_tokens, prompt_version=PROMPT_VERSION,
                       prompt=prompt, time=datetime.now(timezone.utc).isoformat(timespec="seconds"))
            for attempt in range(6):
                try:
                    t0 = time.time()
                    if args.backend == "ollama":
                        # API gốc của Ollama để truyền num_gpu (0 = chạy CPU; driver CUDA 12.3 trên máy
                        # này làm Ollama 0.40 lỗi "device kernel image is invalid")
                        r = requests.post("http://localhost:11434/api/chat", timeout=600, json={
                            "model": args.model, "stream": False,
                            "messages": [{"role": "user", "content": prompt}],
                            "options": {"temperature": args.temperature, "num_predict": args.max_tokens,
                                        "num_gpu": args.num_gpu, "seed": seed * 100 + j}})
                        r.raise_for_status()
                        d = r.json()
                        rec.update(status="ok", output=d["message"]["content"],
                                   finish_reason="length" if d.get("done_reason") == "length" else "stop",
                                   latency_s=round(time.time() - t0, 2), num_gpu=args.num_gpu,
                                   usage={"prompt_tokens": d.get("prompt_eval_count"),
                                          "completion_tokens": d.get("eval_count")})
                        n_ok += 1
                        break
                    resp = client.chat.completions.create(
                        model=args.model, messages=[{"role": "user", "content": prompt}],
                        temperature=args.temperature, max_tokens=args.max_tokens)
                    ch = resp.choices[0]
                    rec.update(status="ok", output=ch.message.content or "", finish_reason=ch.finish_reason,
                               latency_s=round(time.time() - t0, 2),
                               usage=resp.usage.model_dump() if resp.usage else None)
                    n_ok += 1
                    break
                except Exception as e:  # ghi lỗi lại, KHÔNG bao giờ tính là PASS
                    msg = f"{type(e).__name__}: {str(e)[:300]}"
                    rec.update(status="error", output=None, error=msg)
                    if "429" in msg or "RESOURCE_EXHAUSTED" in msg or "503" in msg:
                        wait = 2 ** attempt * 5
                        print(f"  rate limit / quá tải, chờ {wait}s")
                        time.sleep(wait)
                        continue
                    break
            if rec["status"] == "error":
                n_err += 1
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
            f.flush()
            if (i + 1) % 20 == 0:
                print(f"  {i + 1}/{len(todo)}  ok={n_ok} err={n_err}")
            if args.sleep:
                time.sleep(args.sleep)
    print(f"xong: ok={n_ok} err={n_err} -> {out}")


if __name__ == "__main__":
    main()

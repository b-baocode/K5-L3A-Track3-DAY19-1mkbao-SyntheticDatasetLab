"""Environment một lượt: reset(seed) -> prompt; step(output) -> chấm; verify.

Bốn phần theo guide:
    reset(seed)   tạo task + state đầu (cùng seed -> cùng task)
    actions       model được viết một câu trả lời văn bản
    step(action)  ghi output vào state, kết thúc episode
    verify(state) PASS/FAIL + lý do (env/verifier.py)
"""
from __future__ import annotations

from .tasks import make_task
from .verifier import verify

# p1 (pilot, data/pilot_qwen1.5b.jsonl): chỉ mô tả định dạng -> qwen2.5:1.5b PASS 0/20, đa số sai định dạng.
# p2: thêm một ví dụ định dạng ngắn (bài khác, không lộ đáp án của task).
PROMPT_VERSION = "p2"
PROMPT = (
    "Giải bài toán sau. Trình bày ngắn gọn từng bước tính.\n"
    "Dòng cuối cùng PHẢI là: ANSWER: <chỉ một số nguyên>. Không viết gì sau dòng đó.\n\n"
    "Ví dụ định dạng:\n"
    "Bài toán: An có 5 quả táo, mua thêm 2 túi, mỗi túi 3 quả. Hỏi An có bao nhiêu quả?\n"
    "Bước 1: 2 × 3 = 6\n"
    "Bước 2: 5 + 6 = 11\n"
    "ANSWER: 11\n\n"
    "Bài toán: {question}"
)


class MathEnv:
    def reset(self, seed: int, **kw) -> str:
        self.task = make_task(seed, **kw)
        self.output = None
        self.done = False
        return PROMPT.format(question=self.task["question"])

    def step(self, output: str) -> dict:
        assert not self.done, "episode đã kết thúc, gọi reset()"
        self.output = output
        self.done = True
        ok, reason = verify(output, self.task)
        return {"pass": ok, "reason": reason}


def reference_solution(task: dict) -> str:
    """Lời giải tham chiếu sinh từ code. Dùng để kiểm task giải được và verifier nhận đúng."""
    return "\n".join(task["steps"]) + f"\nANSWER: {task['answer']}"

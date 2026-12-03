# Số liệu dataset (`data/pilot3_qwen3b.jsonl`)

- Model: qwen2.5:3b
- Rollouts: 20 trên 10 task (API ok 20, lỗi 0)
- Loại vì task mơ hồ: 0 task / 0 lượt; PASS trên phần hợp lệ: 18/20 = 90.0%
- PASS: 18/20 = 90.0%
- Giữ sau dedupe: 18 (bỏ 0 trùng)
- Cặp DPO: 2
- Task có cả PASS lẫn FAIL: 2 · toàn PASS: 8 · không PASS nào: 0

| Lý do loại | số mẫu |
|---|---|
| answer_not_integer | 1 |
| wrong_answer | 1 |

| Level | PASS / n |
|---|---|
| 1 | 4/4 (100%) |
| 2 | 11/12 (92%) |
| 3 | 3/4 (75%) |

| Template | PASS / n |
|---|---|
| age | 4/4 (100%) |
| boxes | 1/2 (50%) |
| saving | 8/8 (100%) |
| shopping | 4/4 (100%) |
| work | 1/2 (50%) |

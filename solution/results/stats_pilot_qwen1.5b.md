# Số liệu dataset (`data/pilot_qwen1.5b.jsonl`)

- Model: qwen2.5:1.5b
- Rollouts: 20 trên 10 task (API ok 20, lỗi 0)
- Loại vì task mơ hồ: 0 task / 0 lượt; PASS trên phần hợp lệ: 0/20 = 0.0%
- PASS: 0/20 = 0.0%
- Giữ sau dedupe: 0 (bỏ 0 trùng)
- Cặp DPO: 0
- Task có cả PASS lẫn FAIL: 0 · toàn PASS: 0 · không PASS nào: 10

| Lý do loại | số mẫu |
|---|---|
| no_answer_line | 13 |
| answer_not_last_line | 4 |
| multiple_answers | 1 |
| answer_not_integer | 1 |
| wrong_answer | 1 |

| Level | PASS / n |
|---|---|
| 1 | 0/4 (0%) |
| 2 | 0/12 (0%) |
| 3 | 0/4 (0%) |

| Template | PASS / n |
|---|---|
| age | 0/4 (0%) |
| boxes | 0/2 (0%) |
| saving | 0/8 (0%) |
| shopping | 0/4 (0%) |
| work | 0/2 (0%) |

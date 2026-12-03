# Số liệu dataset (`data/pilot2_qwen1.5b.jsonl`)

- Model: qwen2.5:1.5b
- Rollouts: 20 trên 10 task (API ok 20, lỗi 0)
- Loại vì task mơ hồ: 0 task / 0 lượt; PASS trên phần hợp lệ: 1/20 = 5.0%
- PASS: 1/20 = 5.0%
- Giữ sau dedupe: 1 (bỏ 0 trùng)
- Cặp DPO: 1
- Task có cả PASS lẫn FAIL: 1 · toàn PASS: 0 · không PASS nào: 9

| Lý do loại | số mẫu |
|---|---|
| answer_not_last_line | 7 |
| no_answer_line | 4 |
| wrong_answer | 4 |
| answer_not_integer | 3 |
| multiple_answers | 1 |

| Level | PASS / n |
|---|---|
| 1 | 0/4 (0%) |
| 2 | 1/12 (8%) |
| 3 | 0/4 (0%) |

| Template | PASS / n |
|---|---|
| age | 0/4 (0%) |
| boxes | 0/2 (0%) |
| saving | 0/8 (0%) |
| shopping | 1/4 (25%) |
| work | 0/2 (0%) |

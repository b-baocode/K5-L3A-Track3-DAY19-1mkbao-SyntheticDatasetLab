# Số liệu dataset (`data/rollouts.jsonl`)

- Model: qwen2.5:3b
- Rollouts: 200 trên 50 task (API ok 200, lỗi 0)
- Loại vì task mơ hồ: 11 task / 44 lượt; PASS trên phần hợp lệ: 108/156 = 69.2%
- PASS: 108/200 = 54.0%
- Giữ sau dedupe: 108 (bỏ 0 trùng)
- Cặp DPO: 32
- Task có cả PASS lẫn FAIL: 25 · toàn PASS: 13 · không PASS nào: 1

| Lý do loại | số mẫu |
|---|---|
| task_ambiguous | 44 |
| wrong_answer | 38 |
| answer_not_integer | 5 |
| multiple_answers | 3 |
| no_answer_line | 2 |

| Level | PASS / n |
|---|---|
| 3 | 108/200 (54%) |

| Template | PASS / n |
|---|---|
| age | 18/24 (75%) |
| boxes | 13/28 (46%) |
| saving | 41/52 (79%) |
| shopping | 20/28 (71%) |
| travel | 0/44 (0%) |
| work | 16/24 (67%) |

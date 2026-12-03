# Số liệu dataset (`data/rollouts.jsonl + data/rollouts_v2_travel_L3.jsonl + data/rollouts_v2_L2.jsonl + data/rollouts_v2_L1.jsonl`)

- Model: qwen2.5:3b
- Rollouts: 480 trên 120 task (API ok 480, lỗi 0)
- Loại vì task mơ hồ: 11 task / 44 lượt; PASS trên phần hợp lệ: 312/436 = 71.6%
- PASS: 312/480 = 65.0%
- Giữ sau dedupe: 312 (bỏ 0 trùng)
- Cặp DPO: 76
- Task có cả PASS lẫn FAIL: 60 · toàn PASS: 46 · không PASS nào: 3

| Lý do loại | số mẫu |
|---|---|
| wrong_answer | 102 |
| task_ambiguous | 44 |
| answer_not_integer | 13 |
| multiple_answers | 4 |
| no_answer_line | 3 |
| answer_has_extra_text | 2 |

| Level | PASS / n |
|---|---|
| 1 | 73/80 (91%) |
| 2 | 118/160 (74%) |
| 3 | 121/196 (62%) |

| Template | PASS / n |
|---|---|
| age | 58/68 (85%) |
| boxes | 35/72 (49%) |
| saving | 91/108 (84%) |
| shopping | 57/76 (75%) |
| travel | 38/68 (56%) |
| work | 33/44 (75%) |

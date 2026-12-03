# Số liệu dataset (`data/rollouts_v2_L2.jsonl`)

- Model: qwen2.5:3b
- Rollouts: 160 trên 40 task (API ok 160, lỗi 0)
- Loại vì task mơ hồ: 0 task / 0 lượt; PASS trên phần hợp lệ: 118/160 = 73.8%
- PASS: 118/160 = 73.8%
- Giữ sau dedupe: 118 (bỏ 0 trùng)
- Cặp DPO: 26
- Task có cả PASS lẫn FAIL: 21 · toàn PASS: 18 · không PASS nào: 1

| Lý do loại | số mẫu |
|---|---|
| wrong_answer | 34 |
| answer_not_integer | 7 |
| multiple_answers | 1 |

| Level | PASS / n |
|---|---|
| 2 | 118/160 (74%) |

| Template | PASS / n |
|---|---|
| age | 32/36 (89%) |
| boxes | 15/32 (47%) |
| saving | 19/24 (79%) |
| shopping | 25/36 (69%) |
| travel | 18/20 (90%) |
| work | 9/12 (75%) |

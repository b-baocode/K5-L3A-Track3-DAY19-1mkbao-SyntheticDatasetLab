# Số liệu dataset (`data/rollouts_v2_L1.jsonl`)

- Model: qwen2.5:3b
- Rollouts: 80 trên 20 task (API ok 80, lỗi 0)
- Loại vì task mơ hồ: 0 task / 0 lượt; PASS trên phần hợp lệ: 73/80 = 91.2%
- PASS: 73/80 = 91.2%
- Giữ sau dedupe: 73 (bỏ 0 trùng)
- Cặp DPO: 5
- Task có cả PASS lẫn FAIL: 5 · toàn PASS: 15 · không PASS nào: 0

| Lý do loại | số mẫu |
|---|---|
| wrong_answer | 6 |
| answer_not_integer | 1 |

| Level | PASS / n |
|---|---|
| 1 | 73/80 (91%) |

| Template | PASS / n |
|---|---|
| age | 8/8 (100%) |
| boxes | 7/12 (58%) |
| saving | 31/32 (97%) |
| shopping | 12/12 (100%) |
| travel | 7/8 (88%) |
| work | 8/8 (100%) |

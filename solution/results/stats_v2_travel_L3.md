# Số liệu dataset (`data/rollouts_v2_travel_L3.jsonl`)

- Model: qwen2.5:3b
- Rollouts: 40 trên 10 task (API ok 40, lỗi 0)
- Loại vì task mơ hồ: 0 task / 0 lượt; PASS trên phần hợp lệ: 13/40 = 32.5%
- PASS: 13/40 = 32.5%
- Giữ sau dedupe: 13 (bỏ 0 trùng)
- Cặp DPO: 13
- Task có cả PASS lẫn FAIL: 9 · toàn PASS: 0 · không PASS nào: 1

| Lý do loại | số mẫu |
|---|---|
| wrong_answer | 24 |
| answer_has_extra_text | 2 |
| no_answer_line | 1 |

| Level | PASS / n |
|---|---|
| 3 | 13/40 (32%) |

| Template | PASS / n |
|---|---|
| travel | 13/40 (32%) |

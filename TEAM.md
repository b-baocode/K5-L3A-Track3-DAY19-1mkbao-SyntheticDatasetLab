# Team

LAB 19 · Dataset từ environment của bạn. Nhóm 1–3 người · 105 phút trong buổi · nộp 12:45–13:00.

Hai phần: **environment** (task + verifier) và **dataset** (sinh → chấm → lọc). Nộp ba thứ: code, dataset, README một trang. Cách chấm: [RUBRIC.md](RUBRIC.md).

## Thông tin nhóm

- Tên nhóm (`TenNhom`, không dấu, không khoảng trắng): 1mkbao
- Lớp: `L3A`
- Nơi nộp: thư mục [`solution/`](solution/) trong repo https://github.com/b-baocode/K5-L3A-Track3-DAY19-1mkbao-SyntheticDatasetLab. Bắt đầu đọc từ [solution/README.md](solution/README.md).
- Task nhóm chọn: toán lời văn tiếng Việt nhiều bước, đáp án số nguyên, sinh bằng code theo seed. Verifier đọc dòng `ANSWER:` cuối cùng và so với đáp án tính bằng code.

## Thành viên

Họ tên đầy đủ và MSSV của mọi thành viên. Nhóm một người chỉ điền dòng 1; nhóm hai người để trống dòng 3.

Vai do nhóm tự chia theo hai phần của lab:

- **Environment:** task, `reset` / action / `step`, chỗ model làm việc.
- **Verifier:** code trả PASS hoặc FAIL kèm lý do, và một ca đã thử lừa verifier (kết quả, và cách vá nếu lách được).
- **Dataset và README:** số lượt sinh, số giữ, vài mẫu bị loại kèm lý do, giới hạn còn thiếu.

| STT | Họ và tên   | MSSV        | Vai                                      |
| --: | ----------- | ----------- | ---------------------------------------- |
|   1 | Ngô Gia Bảo | 2A212603482 | Environment, Verifier, Dataset và README |
|   2 |             |             |                                          |
|   3 |             |             |                                          |

## Cá nhân

Mỗi thành viên tự viết một mục bên dưới (chép mẫu, đổi tiêu đề thành họ tên không dấu và MSSV, ví dụ `## NguyenVanAn-20241234`).

## NgoGiaBao-2A212603482

### Phần việc phụ trách

Cả hai phần:

- **Phần 1:** environment và verifier, gồm [solution/env/tasks.py](solution/env/tasks.py), [solution/env/env.py](solution/env/env.py), [solution/env/verifier.py](solution/env/verifier.py), [solution/redteam.py](solution/redteam.py) và [solution/tests/test_env.py](solution/tests/test_env.py).
- **Phần 2:** sinh, chấm, lọc và kiểm tay, gồm [solution/generate.py](solution/generate.py), [solution/build_dataset.py](solution/build_dataset.py), [solution/audit_human.py](solution/audit_human.py) và [solution/README.md](solution/README.md).

### Đóng góp cụ thể

- **Task:** 6 dạng bài toán lời văn tiếng Việt (mua sắm, đóng hộp, tiết kiệm, tuổi, quãng đường, năng suất) × 3 mức khó. Level 3 có câu gây nhiễu. Đáp án tính bằng code. Task nào có đáp án trùng một số trong đề thì sinh lại. Lời giải tham chiếu PASS 5000/5000 task.
- **Verifier:** dòng cuối phải là `ANSWER: <số nguyên>[ đơn vị]`. FAIL kèm lý do khi output rỗng, quá dài, không có dòng ANSWER, nhiều đáp án, ANSWER không ở cuối, không phải số nguyên, thừa chữ, hoặc sai đáp số.
- **Thử lừa verifier:** 20 kiểu output × 60 task. Bản ngây thơ "output chứa đáp án" PASS 423 lượt câu sai. Bản "số cuối = đáp án" PASS 241. Bản dùng thật PASS 0, đổi lại FAIL 120 lượt câu đúng nhưng sai định dạng. Kiểm tay xác nhận giới hạn còn lại: 1/15 mẫu PASS có lập luận sai nhưng vẫn ra đúng đáp số.
- **Sửa lỗi đề (task v2):** đề `travel` level 3 ở v1 viết mơ hồ: PASS 1/44, trong đó 28/44 lượt ra `đáp án − X`. Sau khi viết lại ở v2: PASS 13/40, lỗi kiểu này chỉ còn 2/37. Dữ liệu v1 của dạng này bị loại khỏi dataset với lý do `task_ambiguous`.
- **Dataset:** `qwen2.5:3b`, 4 run, 480 lượt trên 120 task.
  - PASS 312/436 lượt hợp lệ (71.6%).
  - Giữ 312 mẫu SFT và 76 cặp DPO. Loại 168 mẫu, mỗi mẫu kèm lý do.
  - PASS theo level: L1 91%, L2 74%, L3 62%.
- **Kiểm tay (tự chấm mù 30 mẫu):** đáp án code khớp với tôi 30/30, verifier khớp 30/30.
- **GPU:** cập nhật driver NVIDIA từ 546.18 lên 621.47 để Ollama chạy được GPU; tốc độ sinh 22.3 token/s so với 9.8 token/s trên CPU (cùng một câu hỏi thử).
- **AI coding assistant:** dùng Claude Code để viết code, chạy pipeline và đọc thêm 20 mẫu. Đã ghi trong README.

### Bằng chứng

- **Code:** [solution/](solution/), branch `lab19-solution`. Commit đầu là `fbc1842`; các commit sau xem `git log`.
- **Dữ liệu:**
  - Raw: [rollouts.jsonl](solution/data/rollouts.jsonl) (200), [rollouts_v2_travel_L3.jsonl](solution/data/rollouts_v2_travel_L3.jsonl) (40), [rollouts_v2_L2.jsonl](solution/data/rollouts_v2_L2.jsonl) (160), [rollouts_v2_L1.jsonl](solution/data/rollouts_v2_L1.jsonl) (80).
  - Đã lọc: [sft.jsonl](solution/data/sft.jsonl) (312), [dpo_pairs.jsonl](solution/data/dpo_pairs.jsonl) (76), [rejected.jsonl](solution/data/rejected.jsonl) (168).
- **Số liệu:** [stats.md](solution/results/stats.md), [redteam.md](solution/results/redteam.md), [audit_human_result.md](solution/results/audit_human_result.md), [audit.md](solution/results/audit.md).
- **Tính lại:**
  ```bash
  cd solution && PYTHONUTF8=1 PYTHONPATH=. python build_dataset.py --in data/rollouts.jsonl data/rollouts_v2_travel_L3.jsonl data/rollouts_v2_L2.jsonl data/rollouts_v2_L1.jsonl
  PYTHONUTF8=1 PYTHONPATH=. python audit_human.py score
  ```
  Hai lệnh này chấm lại 480 lượt và 30 mẫu kiểm tay, in ra đúng các số ở trên.
- **Chưa làm:**
  - Verifier chưa kiểm từng bước lập luận.
  - Run L3 chính vẫn dùng task v1, chưa chạy lại bằng v2.
  - Chưa train thử trên dataset.

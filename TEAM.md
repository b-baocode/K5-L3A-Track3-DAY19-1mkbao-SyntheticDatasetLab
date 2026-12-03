# Team

LAB 19 · Dataset từ environment của bạn. Nhóm 1–3 người · 105 phút trong buổi · nộp 12:45–13:00.

Hai phần: **environment** (task + verifier) và **dataset** (sinh → chấm → lọc). Nộp ba thứ: code, dataset, README một trang. Cách chấm: [RUBRIC.md](RUBRIC.md).

## Thông tin nhóm

- Tên nhóm (`TenNhom`, không dấu, không khoảng trắng): NgoGiaBao
- Lớp: `L3A`
- Nơi nộp: thư mục [`solution/`](solution/) trong repo https://github.com/b-baocode/K5-L3A-Track3-DAY19-1mkbao-SyntheticDatasetLab. Bắt đầu đọc từ [solution/README.md](solution/README.md).
- Task nhóm chọn: toán lời văn tiếng Việt nhiều bước, đáp án số nguyên, sinh bằng code theo seed. Verifier đọc dòng `ANSWER:` cuối cùng và so với đáp án tính bằng code.

## Thành viên

Họ tên đầy đủ và MSSV của mọi thành viên. Nhóm một người chỉ điền dòng 1; nhóm hai người để trống dòng 3.

Vai do nhóm tự chia theo hai phần của lab:

- **Environment:** task, `reset` / action / `step`, chỗ model làm việc.
- **Verifier:** code trả PASS hoặc FAIL kèm lý do, và một ca đã thử lừa verifier (kết quả, và cách vá nếu lách được).
- **Dataset và README:** số lượt sinh, số giữ, vài mẫu bị loại kèm lý do, giới hạn còn thiếu.

| STT | Họ và tên | MSSV | Vai |
| --: | --------- | ---- | --- |
|   1 | Ngô Gia Bảo | 2A212603482 | Environment, Verifier, Dataset và README |
|   2 |           |      |     |
|   3 |           |      |     |

## Cá nhân

Mỗi thành viên tự viết một mục bên dưới (chép mẫu, đổi tiêu đề thành họ tên không dấu và MSSV, ví dụ `## NguyenVanAn-20241234`).

## NgoGiaBao-2A212603482

### Phần việc phụ trách

Cả hai phần:
- **Phần 1:** environment và verifier, gồm [solution/env/tasks.py](solution/env/tasks.py), [solution/env/env.py](solution/env/env.py), [solution/env/verifier.py](solution/env/verifier.py), [solution/redteam.py](solution/redteam.py) và [solution/tests/test_env.py](solution/tests/test_env.py).
- **Phần 2:** sinh, chấm, lọc, gồm [solution/generate.py](solution/generate.py), [solution/build_dataset.py](solution/build_dataset.py) và [solution/README.md](solution/README.md).

### Đóng góp cụ thể

- **Task:** 6 dạng bài toán lời văn tiếng Việt (mua sắm, đóng hộp, tiết kiệm, tuổi, quãng đường, năng suất) × 3 mức khó. Level 3 có câu gây nhiễu. Đáp án tính bằng code. Task nào có đáp án trùng một số trong đề thì sinh lại. Lời giải tham chiếu PASS 5000/5000 task.
- **Verifier:** dòng cuối phải là `ANSWER: <số nguyên>[ đơn vị]`. FAIL kèm lý do khi output rỗng, quá dài, không có dòng ANSWER, nhiều đáp án, ANSWER không ở cuối, không phải số nguyên, thừa chữ, hoặc sai đáp số.
- **Thử lừa verifier:** 20 kiểu output × 60 task. Bản ngây thơ "output chứa đáp án" PASS 423 lượt câu sai. Bản "số cuối = đáp án" PASS 241. Bản dùng thật PASS 0, đổi lại FAIL 120 lượt câu đúng nhưng sai định dạng. Verifier vẫn chưa bắt được ca "đúng đáp số, sai lập luận".
- **Dataset:** `qwen2.5:3b`, 50 task × 4 lượt = 200 lượt.
  - Loại 44 lượt (11 task) vì đề dạng `travel` level 3 viết mơ hồ. Lỗi này phát hiện khi đọc output: 28/44 lượt ra đúng `đáp án − X`.
  - PASS 108/156 lượt hợp lệ (69.2%). Giữ 108 mẫu SFT và 32 cặp DPO.
  - Loại 92 mẫu, mỗi mẫu kèm lý do.
  - Kiểm tay 20 mẫu: verifier khớp 20/20.
- **AI coding assistant:** dùng Claude Code để viết code, chạy pipeline và đọc 20 mẫu kiểm tay. Đã ghi trong README.

### Bằng chứng

- **Code:** [solution/](solution/). Commit `fbc1842` trên branch `lab19-solution`.
- **Dữ liệu:**
  - Raw: [solution/data/rollouts.jsonl](solution/data/rollouts.jsonl) (200 lượt).
  - Đã lọc: [sft.jsonl](solution/data/sft.jsonl) (108), [dpo_pairs.jsonl](solution/data/dpo_pairs.jsonl) (32), [rejected.jsonl](solution/data/rejected.jsonl) (92).
- **Số liệu:** [stats.md](solution/results/stats.md), [redteam.md](solution/results/redteam.md), [audit.md](solution/results/audit.md).
- **Tính lại:**
  ```bash
  cd solution && PYTHONUTF8=1 PYTHONPATH=. python build_dataset.py --in data/rollouts.jsonl
  ```
  Lệnh này chấm lại 200 lượt và in ra đúng các số ở trên.
- **Chưa làm:**
  - Chưa viết lại template `travel`.
  - Chưa chạy level 1–2 ở quy mô lớn.
  - Chưa có người kiểm tay (lượt kiểm 20 mẫu do AI đọc).
  - Chưa chạy được GPU vì driver CUDA quá cũ so với Ollama.

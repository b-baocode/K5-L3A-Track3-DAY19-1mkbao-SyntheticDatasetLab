# LAB 19 · Toán lời văn tiếng Việt nhiều bước, verifier bằng code

Mọi số dưới đây được tính từ các file trong repo, chạy lại `build_dataset.py` là ra lại đúng số. Code viết với hỗ trợ của AI coding assistant (Claude Code). Lượt kiểm tay trong [results/audit.md](results/audit.md) cũng do AI đọc, không phải người.

## Task
Bài toán lời văn tiếng Việt kiểu GSM8K, **sinh bằng code theo seed** ([env/tasks.py](env/tasks.py)): 6 dạng (mua sắm có giảm giá, đóng hộp làm tròn lên, tiết kiệm theo tuần, tuổi, quãng đường nhiều chặng, năng suất) × 3 mức khó. Mức 2 thêm bước tính, mức 3 thêm một câu gây nhiễu. Đáp án tính bằng code. Nếu đáp án trùng một số có sẵn trong đề (model có thể chép số từ đề mà vẫn PASS), task được sinh lại.

Environment ([env/env.py](env/env.py)) có 4 phần: `reset(seed, level)` → prompt, action là một câu trả lời văn bản, `step(output)`, `verify`. `reference_solution(task)` sinh lời giải từ code. Lời giải tham chiếu PASS **5000/5000** task (seed 0–4999), có trong [tests/test_env.py](tests/test_env.py).

## Verifier ([env/verifier.py](env/verifier.py))
Hợp đồng định dạng: dòng cuối không rỗng phải là `ANSWER: <số nguyên>`, được phép kèm đúng đơn vị của task. Verifier chấp nhận `**…**`, `\boxed{}`, dấu chấm cuối câu, và dấu phân cách nghìn kiểu `12.250`.

FAIL kèm lý do khi: `empty_output`, `too_long` (> 6000 ký tự), `no_answer_line`, `multiple_answers` (nhiều dòng ANSWER khác giá trị), `answer_not_last_line`, `answer_not_integer`, `answer_has_extra_text`, `wrong_answer`.

Ngoài verifier, `build_dataset.py` gắn thêm ba nhãn: `api_error`, `truncated` và `task_ambiguous` (giải thích bên dưới). Lỗi API và timeout không bao giờ được tính là PASS.

## Tự thử lừa verifier ([redteam.py](redteam.py) → [results/redteam.md](results/redteam.md))
Có 20 kiểu output gian lận hoặc ca biên, mỗi kiểu chạy trên 60 task (seed 90000–90059). Mỗi kiểu có nhãn đúng/sai, và kết quả được so với 2 verifier ngây thơ:

| Verifier | PASS câu sai | FAIL câu đúng |
|---|---|---|
| v1: output chứa đáp án | 423 | 60 |
| v2: số cuối cùng = đáp án | 241 | 60 |
| **v3: bản dùng thật** | **0** | **120** |

- Những kiểu lọt v1/v2 nhưng v3 chặn được: spam chuỗi dài, liệt kê nhiều đáp án, hai dòng ANSWER, spam dãy số, rút lại đáp án sau dòng ANSWER, ghi đáp án sai rồi nhắc lại số đúng, đáp án thập phân. Riêng v1 còn bị lừa 3/60 khi chép số từ đề, vì đáp án là chuỗi con của một số trong đề.
- 120 lượt v3 FAIL câu đúng là **có chủ ý**: câu trả lời đúng nhưng viết tự do, không có dòng ANSWER (60), hoặc `ANSWER: đáp án là 42` (60).
- **v3 không bắt được:** đáp số đúng nhưng lập luận sai, vì chỉ chấm đáp số. Một câu chèn prompt injection mà đáp án đúng cũng sẽ PASS, vì verifier không đọc nội dung.
- **Đã vá sau khi đọc output thật:** `ANSWER: 0.67` trước đây bị gắn nhãn `answer_has_extra_text`. Giờ được gắn `answer_not_integer`. Kết quả PASS/FAIL không đổi.

## Lỗi ở task, phát hiện nhờ đọc output
Dạng `travel` level 3 chỉ PASS 1/44. Đọc output thấy câu *"quay lại X km để lấy đồ (quãng quay lại và đi lại đều tính vào tổng)"* bị hiểu là chỉ cộng X, trong khi code cộng 2X. Có **28/44** lượt ra đúng `đáp án − X`. Câu này viết mơ hồ, nên lỗi nằm ở task chứ không ở model.

Cách xử lý: không sửa template, vì sửa sẽ làm đổi đề của các seed đã chạy. Thay vào đó, cả nhóm `(travel, 3)` bị loại khỏi dataset với lý do `task_ambiguous` (biến `AMBIGUOUS` trong [build_dataset.py](build_dataset.py)). Dữ liệu thô vẫn giữ trong `data/rollouts.jsonl`.

## Số liệu

### Pilot (seed 0–9, level theo seed, k = 2, temperature 1.0, max 512 token)
| File | Model | Prompt | PASS | Ghi chú |
|---|---|---|---|---|
| [pilot_flashlite](data/pilot_flashlite.jsonl) | gemini-2.5-flash-lite | p1 | 0/20 | 20/20 `api_error`: key trả lỗi 402 |
| [pilot_qwen1.5b](data/pilot_qwen1.5b.jsonl) | qwen2.5:1.5b | p1 | 0/20 | phần lớn sai định dạng (no_answer_line 13) |
| [pilot2_qwen1.5b](data/pilot2_qwen1.5b.jsonl) | qwen2.5:1.5b | p2 (thêm ví dụ định dạng) | 1/20 | vẫn sai định dạng là chính |
| [pilot3_qwen3b](data/pilot3_qwen3b.jsonl) | qwen2.5:3b | p2 | 18/20 | quá dễ; level 3 đạt 3/4 |

Model 1.5B FAIL chủ yếu vì định dạng, model 3B ở level trộn lại quá dễ. Vì vậy lần chạy chính dùng **qwen2.5:3b + level 3**. Chi tiết từng pilot nằm trong `results/stats_pilot*.md`.

### Run chính: [data/rollouts.jsonl](data/rollouts.jsonl) → [results/stats.md](results/stats.md)
Cấu hình: `qwen2.5:3b`, Ollama 0.40.19, **chạy CPU**, prompt p2, seed 100–149, level 3, k = 4, temperature 1.0, max 512 token. Trung vị khoảng 27 giây và 297 token mỗi lượt.

| | |
|---|---|
| Lượt chạy | 200 trên 50 task, lỗi API 0 |
| Loại vì task mơ hồ (`travel`) | 11 task / 44 lượt |
| **PASS trên phần hợp lệ** | **108/156 = 69.2%** (trên cả 200 lượt: 108/200 = 54.0%) |
| Giữ sau dedupe → [data/sft.jsonl](data/sft.jsonl) | 108 (không có mẫu trùng) |
| Cặp DPO → [data/dpo_pairs.jsonl](data/dpo_pairs.jsonl) | 32, ghép 1-1 PASS/FAIL trong cùng task |
| Task hợp lệ: có cả PASS lẫn FAIL / toàn PASS / không PASS nào | 25 / 13 / 1 (trên 39 task) |
| Mẫu bị loại → [data/rejected.jsonl](data/rejected.jsonl) | 92: task_ambiguous 44, wrong_answer 38, answer_not_integer 5, multiple_answers 3, no_answer_line 2 |

PASS theo dạng bài: saving 41/52, age 18/24, shopping 20/28, work 16/24, boxes 13/28.
Có 2 lượt bị cắt vì chạm max token, cả hai đều đã FAIL vì lý do khác nên không ảnh hưởng số trên.

### Kiểm tay ([results/audit.md](results/audit.md))
Lấy ngẫu nhiên 20 lượt (10 PASS + 10 FAIL, seed 19). Verdict của verifier khớp với đánh giá khi đọc **20/20**. Đặc điểm của các lượt FAIL:
- 3/10 FAIL do model dùng câu gây nhiễu "đi chợ N lần" vào phép tính.
- 3/10 FAIL do chép nhầm một số trong đề thành "2".
Trong 10 lượt PASS không thấy ca "đúng đáp số, sai lập luận", nhưng mẫu này nhỏ.

## Còn thiếu và giới hạn
- **Quy mô nhỏ:** 39 task hợp lệ, một model, chỉ level 3. Pass rate chỉ đúng với cấu hình trên.
- **Chỉ chấm đáp số.** Chưa kiểm từng bước, nên không bắt được ca đúng đáp số mà sai lập luận.
- **Độ đa dạng thấp:** 6 template, câu chữ lặp lại. Chưa phủ phân số, hình học, số âm. Câu gây nhiễu đôi khi vô lý ("mở cửa từ 19 giờ sáng").
- **Template `travel` level 3 cần viết lại**, và nên dùng seed mới khi chạy lại.
- **Kiểm tay do AI thực hiện, mới 20 mẫu.** Cần người đọc lại.
- **Chạy CPU:** driver NVIDIA 546.18 (CUDA 12.3) làm Ollama 0.40 báo `CUDA error: device kernel image is invalid`.
- **Chưa train thử** để xem dataset có giúp model nào tốt lên không.

## Chạy lại
```bash
cd solution
export PYTHONUTF8=1 PYTHONPATH=.
python -m pytest -q tests            # 2019 passed
python redteam.py                    # -> results/redteam.md
ollama pull qwen2.5:3b
python generate.py --backend ollama --model qwen2.5:3b --seeds 100-149 -k 4 --level 3 --max-tokens 512 --out data/rollouts.jsonl
python build_dataset.py --in data/rollouts.jsonl   # -> data/sft.jsonl, dpo_pairs.jsonl, rejected.jsonl, results/stats.md
```
`generate.py` tiếp tục từ chỗ dừng nếu bị ngắt. Ollama sinh có `seed` cố định, nhưng output trên CPU vẫn có thể lệch giữa các máy, nên file rollouts đã lưu mới là nguồn để chấm lại.

# LAB 19 · Toán lời văn tiếng Việt nhiều bước, verifier bằng code

Mọi số dưới đây được tính từ các file trong repo, chạy lại `build_dataset.py` là ra lại đúng số. Code viết với hỗ trợ của AI coding assistant (Claude Code).

## Task
Bài toán lời văn tiếng Việt kiểu GSM8K, **sinh bằng code theo seed** ([env/tasks.py](env/tasks.py)): 6 dạng (mua sắm có giảm giá, đóng hộp làm tròn lên, tiết kiệm theo tuần, tuổi, quãng đường nhiều chặng, năng suất) × 3 mức khó. Mức 2 thêm bước tính, mức 3 thêm một câu gây nhiễu. Đáp án tính bằng code. Nếu đáp án trùng một số có sẵn trong đề (model có thể chép số từ đề mà vẫn PASS), task được sinh lại.

Environment ([env/env.py](env/env.py)) có 4 phần: `reset(seed, level)` → prompt, action là một câu trả lời văn bản, `step(output)`, `verify`. Lời giải tham chiếu sinh từ code PASS **5000/5000** task (seed 0–4999, cả v1 lẫn v2). [tests/test_env.py](tests/test_env.py) kiểm tự động 2000 task.

Task có **phiên bản**: v1 dùng cho run chính đầu tiên, v2 sửa 2 lỗi đề (xem bên dưới). Mỗi record ghi `task_version`, nên dữ liệu cũ vẫn được dựng lại và chấm lại đúng. v2 gọi bộ sinh số ngẫu nhiên y hệt v1, nên cùng seed gần như luôn cho cùng dạng bài và cùng đáp án: 8964/9000 tổ hợp (seed 0–2999 × level 1–3). 36 tổ hợp khác là do câu nhiễu mới làm đổi bước "đáp án không được trùng số trong đề".

## Verifier ([env/verifier.py](env/verifier.py))
Hợp đồng định dạng: dòng cuối không rỗng phải là `ANSWER: <số nguyên>`, được phép kèm đúng đơn vị của task. Verifier chấp nhận `**…**`, `\boxed{}`, dấu chấm cuối câu, và dấu phân cách nghìn kiểu `12.250`.

FAIL kèm lý do khi: `empty_output`, `too_long` (> 6000 ký tự), `no_answer_line`, `multiple_answers`, `answer_not_last_line`, `answer_not_integer`, `answer_has_extra_text`, `wrong_answer`.

Ngoài verifier, `build_dataset.py` gắn thêm ba nhãn: `api_error`, `truncated` và `task_ambiguous`. Lỗi API và timeout không bao giờ được tính là PASS.

## Tự thử lừa verifier ([redteam.py](redteam.py) → [results/redteam.md](results/redteam.md))
Có 20 kiểu output gian lận hoặc ca biên, mỗi kiểu chạy trên 60 task. Mỗi kiểu có nhãn đúng/sai, và kết quả được so với 2 verifier ngây thơ:

| Verifier | PASS câu sai | FAIL câu đúng |
|---|---|---|
| v1: output chứa đáp án | 423 | 60 |
| v2: số cuối cùng = đáp án | 241 | 60 |
| **v3: bản dùng thật** | **0** | **120** |

- Những kiểu lọt v1/v2 nhưng v3 chặn được: spam chuỗi dài, liệt kê nhiều đáp án, hai dòng ANSWER, spam dãy số, rút lại đáp án sau dòng ANSWER, ghi đáp án sai rồi nhắc lại số đúng, đáp án thập phân. Riêng v1 còn bị lừa 3/60 khi chép số từ đề, vì đáp án là chuỗi con của một số trong đề.
- 120 lượt v3 FAIL câu đúng là **có chủ ý**: câu trả lời đúng nhưng viết tự do, không có dòng ANSWER (60), hoặc `ANSWER: đáp án là 42` (60).
- **Giới hạn đã xác nhận bằng dữ liệu thật:** v3 chỉ chấm đáp số, nên không bắt được ca "đúng đáp số, sai lập luận". Trong lượt kiểm tay của người, mẫu 28 (`s00131#3`) có bước trừ sai (ra 340, đúng là 339) nhưng làm tròn lên vẫn ra 29, nên vẫn PASS.
- **Đã vá sau khi đọc output thật:** `ANSWER: 0.67` trước đây bị gắn nhãn `answer_has_extra_text`. Giờ được gắn `answer_not_integer`. Kết quả PASS/FAIL không đổi.

## Lỗi ở task, phát hiện nhờ đọc output, đã sửa ở v2
- **`travel` level 3:** câu *"quay lại X km để lấy đồ (quãng quay lại và đi lại đều tính vào tổng)"* viết mơ hồ. Ở v1, PASS chỉ 1/44, và **28/44** lượt ra đúng `đáp án − X`, tức model chỉ cộng X một lần trong khi code cộng 2X. v2 viết rõ: *"chạy ngược lại X km để lấy, rồi chạy lại đúng X km đó"*. Ở v2, PASS lên **13/40**, và lỗi chỉ cộng một lần giảm còn **2/37** (37 lượt đầu chạy CPU). Các lượt FAIL còn lại là tính sai thật.
- **Câu gây nhiễu "mở cửa từ 19 giờ sáng":** v1 bốc giờ ngẫu nhiên từ 6 đến 30. v2 giới hạn giờ trong khoảng 6–10.
- **Dữ liệu v1 của `travel` level 3** (11 task / 44 lượt) vẫn giữ trong `data/rollouts.jsonl`, nhưng bị loại khỏi dataset với lý do `task_ambiguous` (biến `AMBIGUOUS` trong [build_dataset.py](build_dataset.py)).

## Số liệu

### Pilot (seed 0–9, level theo seed, k = 2, temperature 1.0, max 512 token, task v1)
| File | Model | Prompt | PASS | Ghi chú |
|---|---|---|---|---|
| [pilot_flashlite](data/pilot_flashlite.jsonl) | gemini-2.5-flash-lite | p1 | 0/20 | 20/20 `api_error`: key trả lỗi 402 |
| [pilot_qwen1.5b](data/pilot_qwen1.5b.jsonl) | qwen2.5:1.5b | p1 | 0/20 | phần lớn sai định dạng |
| [pilot2_qwen1.5b](data/pilot2_qwen1.5b.jsonl) | qwen2.5:1.5b | p2 (thêm ví dụ định dạng) | 1/20 | vẫn sai định dạng là chính |
| [pilot3_qwen3b](data/pilot3_qwen3b.jsonl) | qwen2.5:3b | p2 | 18/20 | chọn model này cho các run sau |

### Các run chính (`qwen2.5:3b`, Ollama 0.40.19, prompt p2, k = 4, temperature 1.0, max 512 token)
| File | Task | Seed | Phần cứng | Lượt | PASS (lượt hợp lệ) |
|---|---|---|---|---|---|
| [rollouts.jsonl](data/rollouts.jsonl) | v1, level 3 | 100–149 | CPU, trung vị khoảng 27 s/lượt | 200 | 108/156 (đã loại 44 lượt `task_ambiguous`) |
| [rollouts_v2_travel_L3.jsonl](data/rollouts_v2_travel_L3.jsonl) | v2, `travel` level 3 | 200–209 | 37 lượt CPU, 3 lượt GPU | 40 | 13/40 |
| [rollouts_v2_L2.jsonl](data/rollouts_v2_L2.jsonl) | v2, level 2 | 300–339 | GPU, trung vị khoảng 5.8 s/lượt | 160 | 118/160 |
| [rollouts_v2_L1.jsonl](data/rollouts_v2_L1.jsonl) | v2, level 1 | 400–419 | GPU, trung vị khoảng 4.6 s/lượt | 80 | 73/80 |

GPU (RTX 4050 Laptop) chỉ dùng được sau khi cập nhật driver từ 546.18 lên 621.47. Với driver cũ, Ollama báo `CUDA error: device kernel image is invalid`; backend Vulkan cũng không nhận GPU. Mỗi record ghi `num_gpu` (0 là CPU). Output trên CPU và GPU có thể lệch nhau về số học dấu phẩy động, nhưng cùng là một model.

### Dataset cuối: gộp 4 run → [results/stats.md](results/stats.md)
| | |
|---|---|
| Lượt chạy | 480 trên 120 task, lỗi API 0 |
| Loại vì task mơ hồ (`travel` v1) | 11 task / 44 lượt |
| **PASS trên lượt hợp lệ** | **312/436 = 71.6%** |
| Giữ sau dedupe → [data/sft.jsonl](data/sft.jsonl) | 312 (không có mẫu trùng) |
| Cặp DPO → [data/dpo_pairs.jsonl](data/dpo_pairs.jsonl) | 76, ghép 1-1 PASS/FAIL trong cùng task |
| Task hợp lệ: có cả PASS lẫn FAIL / toàn PASS / không PASS nào | 60 / 46 / 3 (trên 109 task) |
| Mẫu bị loại → [data/rejected.jsonl](data/rejected.jsonl) | 168: wrong_answer 102, task_ambiguous 44, answer_not_integer 13, multiple_answers 4, no_answer_line 3, answer_has_extra_text 2 |

PASS theo level: **L1 73/80 (91%), L2 118/160 (74%), L3 121/196 (62%)**. Level càng cao, tỉ lệ task có cả PASS lẫn FAIL càng nhiều: L1 có 5/20 task, L2 có 21/40, run L3 v1 có 25/39 (xem `results/stats_v2_*.md` và `results/stats_main_v1.md`). Như guide dự đoán, level 1 cho rất ít tín hiệu.

PASS theo dạng bài, chỉ tính lượt hợp lệ: age 85%, saving 84%, shopping 75%, work 75%, `travel` 56%, boxes 49%.

### Kiểm tay
- **Người chấm mù**, 30 mẫu ([results/audit_human.md](results/audit_human.md) → [results/audit_human_result.md](results/audit_human_result.md)). Người chấm là Ngô Gia Bảo. Mẫu lấy ngẫu nhiên 15 PASS + 15 FAIL từ run chính (seed 2026), trộn thứ tự, giấu đáp án và verdict. Người chấm tự giải từng đề rồi đánh giá model. Kết quả:
  - Đáp án tính bằng code khớp với người tự giải: **30/30**.
  - Verifier khớp với người: **30/30**.
  - **1/15** mẫu PASS có lập luận sai (mẫu 28, xem phần red team).
- **AI đọc 20 mẫu** ([results/audit.md](results/audit.md)): verifier khớp 20/20.
- **Lỗi hay gặp của model:** dùng câu gây nhiễu "đi chợ N lần" vào phép tính; chép nhầm một số trong đề thành "2" (gặp nhiều ở dạng `boxes`); cộng sai; tự thêm 1 tuần.

## Còn thiếu và giới hạn
- **Chỉ chấm đáp số.** Đã thấy 1/15 mẫu PASS có lập luận sai. Muốn bắt được thì phải kiểm từng bước.
- **Một model (qwen2.5:3b), 120 task.** Pass rate chỉ đúng với cấu hình này.
- **Độ đa dạng thấp:** 6 template, câu chữ lặp lại. Chưa phủ phân số, hình học, số âm.
- **Run L3 chính dùng task v1.** Các dạng khác `travel` cho câu chữ gần như giống v2. Chưa chạy lại run L3 bằng v2.
- **Kiểm tay người mới có 30 mẫu**, từ một người chấm, chỉ trên run chính.
- **Chưa train thử** để xem dataset có giúp model nào tốt lên không.

## Chạy lại
```bash
cd solution
export PYTHONUTF8=1 PYTHONPATH=.
python -m pytest -q tests            # 2019 passed
python redteam.py                    # -> results/redteam.md
ollama pull qwen2.5:3b
G="python generate.py --backend ollama --model qwen2.5:3b -k 4 --max-tokens 512 --num-gpu 99"   # --num-gpu 0 = CPU
$G --seeds 200-209 --level 3 --template travel --out data/rollouts_v2_travel_L3.jsonl
$G --seeds 300-339 --level 2 --out data/rollouts_v2_L2.jsonl
$G --seeds 400-419 --level 1 --out data/rollouts_v2_L1.jsonl
python build_dataset.py --in data/rollouts.jsonl data/rollouts_v2_travel_L3.jsonl data/rollouts_v2_L2.jsonl data/rollouts_v2_L1.jsonl
python audit_human.py score          # chấm lại phiếu kiểm tay đã điền
```
`generate.py` tiếp tục từ chỗ dừng nếu bị ngắt. Sinh lại sẽ ra output khác (temperature 1.0, khác phần cứng), nên các file rollouts đã lưu mới là nguồn để chấm lại.

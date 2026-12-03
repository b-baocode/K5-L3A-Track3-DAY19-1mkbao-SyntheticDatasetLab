# Kiểm tay 20 lượt từ run chính

Mẫu: `random.Random(19)`, lấy 10 PASS + 10 FAIL trong `data/rollouts.jsonl`, đã bỏ template `travel` (task mơ hồ, xem README).
Người đọc: **Claude (AI coding assistant), không phải người**. Đọc toàn bộ lời giải của model, so với lời giải tham chiếu, ghi lại verifier đúng hay sai.

| # | task#lượt | dạng | đáp án | verifier | đọc tay | ghi chú |
|---|---|---|---|---|---|---|
| 0 | s00133#3 | saving | 18 | PASS | đúng | lập luận đúng, làm tròn lên đúng |
| 1 | s00101#3 | age | 10 | PASS | đúng | giải phương trình đúng |
| 2 | s00141#2 | saving | 32 | PASS | đúng | |
| 3 | s00127#0 | saving | 25 | PASS | đúng | |
| 4 | s00105#0 | work | 1 | PASS | đúng | |
| 5 | s00126#3 | age | 7 | PASS | đúng | có tự kiểm lại (51 = 3 × 17) |
| 6 | s00110#2 | saving | 17 | PASS | đúng | |
| 7 | s00122#2 | work | 10 | PASS | đúng | lý do làm tròn viết sai chữ ("số giờ phải lẻ"), phép tính đúng |
| 8 | s00118#3 | saving | 3 | PASS | đúng | |
| 9 | s00127#1 | saving | 25 | PASS | đúng | |
| 10 | s00111#2 | boxes | 24 | FAIL multiple_answers | sai | 4 dòng ANSWER (24, 68, 9, 9); bước tính sai, đáp số cuối 9 cũng sai |
| 11 | s00141#1 | saving | 32 | FAIL wrong (33) | sai | tính đúng 32 rồi tự cộng thêm 1 tuần |
| 12 | s00107#1 | boxes | 18 | FAIL wrong (44) | sai | **dùng câu gây nhiễu** "tuần trước đi chợ 3 lần", bỏ quên trứng vỡ |
| 13 | s00141#3 | saving | 32 | FAIL wrong (41) | sai | **dùng câu gây nhiễu** "đi chợ 9 lần" |
| 14 | s00109#3 | boxes | 23 | FAIL wrong (3) | sai | chép nhầm số: "2 × 8" thay vì 8 × 24 |
| 15 | s00106#1 | boxes | 7 | FAIL wrong (16) | sai | chép nhầm "2 × 24"; chia nhầm số |
| 16 | s00147#1 | shopping | 79 | FAIL wrong (88) | sai | cộng sai: 36 + 30 + 117 + 7 ra 180 (đúng là 190) |
| 17 | s00121#3 | boxes | 38 | FAIL wrong (12) | sai | chép nhầm "2 khay" thay vì 9 khay |
| 18 | s00112#2 | boxes | 15 | FAIL wrong (90) | sai | **dùng câu gây nhiễu** "đi chợ 5 lần" |
| 19 | s00110#3 | saving | 17 | FAIL wrong (15) | sai | cộng 1 tuần tiết kiệm vào tiền sẵn có rồi lại chia; làm tròn xuống |

**Kết quả:** verifier khớp với đọc tay **20/20** (10/10 PASS đúng, 10/10 FAIL đúng là sai).
Trong 10 PASS, không thấy ca "đúng đáp số, sai lập luận". Mẫu 20 lượt là nhỏ, nên chưa loại trừ được ca này.

**Quan sát về lỗi của model:**
- 3/10 FAIL do model dùng câu gây nhiễu, cụ thể là câu "đi chợ N lần".
- 3/10 FAIL do chép nhầm một số trong đề thành "2". Cả 3 đều ở dạng `boxes`.
- Lỗi cộng trừ thường, và lỗi về làm tròn lên hay thêm tuần, chiếm phần còn lại.

**Phát hiện thêm khi đọc đề:** câu gây nhiễu "Cửa hàng mở cửa từ 19 giờ sáng" vô lý, vì generator bốc giờ ngẫu nhiên từ 6 đến 30. Câu này không ảnh hưởng đáp án, nhưng làm giảm độ tự nhiên của đề.

# Kết quả kiểm tay (người chấm mù)

- Đã chấm: 30/30
- Đáp án code khớp với người tự giải: 30/30
- Verifier khớp với người (MODEL ĐÚNG ↔ PASS/FAIL): 30/30
- PASS nhưng người đánh giá lập luận sai: 1

| Mẫu | lượt | verifier | người: model đúng? | lập luận | ghi chú |
|---|---|---|---|---|---|
| 01 | s00111#2 | FAIL (multiple_answers) | không | sai | khớp Sai ngay từ 6 × 30 = 24 (đúng là 180) và cộng thêm 24 lần nữa; tổng trứng đúng là 192 → 24 hộp. |
| 02 | s00112#2 | FAIL (wrong_answer) | không | sai | khớp Bị nhiễu bởi "đi chợ 5 lần tuần trước", tự nhân thêm rồi cộng dồn thành 534 trứng; trứng còn lại đúng là 89 → 15 hộp. |
| 03 | s00117#3 | PASS (ok) | có | đúng | khớp Tính chính xác và bỏ qua thông tin nhiễu. |
| 04 | s00147#0 | FAIL (wrong_answer) | không | sai | khớp Cộng sai tổng tiền hàng (36 + 30 + 117 + 7 = 180, đúng là 190), sau giảm 10% còn 171, thối 79. |
| 05 | s00149#3 | PASS (ok) | có | đúng | khớp Lập luận và đáp số đúng; từ "Thanh lý" ở bước 5 hơi lạ nhưng ý giải thích hợp lý. |
| 06 | s00126#3 | PASS (ok) | có | đúng | khớp Giải phương trình và kiểm tra lại chính xác. |
| 07 | s00129#0 | PASS (ok) | có | đúng | khớp Bỏ qua nhiễu 6 km, tính đúng số hạc thiếu (52) và làm tròn lên 8 giờ. |
| 08 | s00104#2 | PASS (ok) | có | đúng | khớp Bỏ qua nhiễu thời tiết, tính đúng số tuần cần tiết kiệm. |
| 09 | s00105#0 | PASS (ok) | có | đúng | khớp Tính đúng số hạc còn thiếu (12) và số giờ Minh cần thêm (1). |
| 10 | s00132#3 | PASS (ok) | có | đúng | khớp Tính đúng các bước và bỏ qua nhiễu. |
| 11 | s00148#3 | FAIL (answer_not_integer) | không | bỏ qua | khớp Chỉ nêu dàn ý các bước mà không tính ra số cụ thể (47 ÷ 14 ≈ 3,36 → 4 giờ). |
| 12 | s00106#1 | FAIL (wrong_answer) | không | sai | khớp Nhân sai 2 × 24 = 48 (đúng là 4 × 24 = 96), trừ bán ra 47 nhưng lại chia 232 ÷ 15; trứng còn lại đúng là 95 → 7 hộp. |
| 13 | s00109#0 | FAIL (wrong_answer) | không | sai | khớp Nhân sai 2 × 24 = 48 (đúng là 8 × 24 = 192), trứng còn lại đúng là 202 → 23 hộp. |
| 14 | s00122#3 | FAIL (wrong_answer) | không | sai | khớp Nhân sai 5 × (5 + 14) = 125 (đúng là 95) và diễn giải rối/sai ở các bước sau; thiếu 49 con → 10 giờ. |
| 15 | s00130#2 | PASS (ok) | có | đúng | khớp Tính đúng tổng tiền, giảm 50% và tiền thối lại. |
| 16 | s00106#0 | FAIL (wrong_answer) | không | sai | khớp Nhân sai 2 × 24 = 48 và gộp cả trứng đã bán ở bước 5; trứng còn lại đúng là 95 → 7 hộp. |
| 17 | s00129#1 | PASS (ok) | có | đúng | khớp Tính và ra đáp án 8 đúng (bước 5 viết nhầm "Truncate" nhưng làm tròn lên đúng). |
| 18 | s00141#1 | FAIL (wrong_answer) | không | sai | khớp Chia đúng 800 ÷ 25 = 32 tuần nhưng bước 5 lại tự cộng thêm 1 tuần thành 33. |
| 19 | s00143#0 | FAIL (wrong_answer) | không | sai | khớp Nhân sai (12 + 11) × 6 = 102 (đúng là 138), biến 12 km thành tốc độ/quãng đường và ra 0; thiếu 10 con → 1 giờ. |
| 20 | s00123#2 | PASS (ok) | có | đúng | khớp Tính đúng số hạc thiếu (23) và số giờ gấp thêm (2), dù tên nhân vật ở đầu câu trả lời bị đổi thành An. |
| 21 | s00126#2 | PASS (ok) | có | đúng | khớp Giải đúng phương trình tuổi và bỏ qua nhiễu. |
| 22 | s00100#1 | FAIL (no_answer_line) | không | sai | khớp Tự suy diễn "6 lần đi chợ là 2 tuần" làm tăng tuổi, giải ra số âm rồi dừng dang dở; đúng là 25 + x = 3(3 + x) → x = 8. |
| 23 | s00131#0 | FAIL (wrong_answer) | không | sai | khớp Tính thiếu trứng ban đầu (144) và nhân sai khay trứng (24 × 9 thay vì 9 × 30); trứng còn lại đúng là 339 → 29 hộp. |
| 24 | s00106#2 | FAIL (wrong_answer) | không | sai | khớp Nhân sai 2 × 24 = 48 và quên trừ 3 quả vỡ; trứng còn lại đúng là 95 → 7 hộp. |
| 25 | s00149#2 | FAIL (wrong_answer) | không | sai | khớp Trừ thêm 60 nghìn bà tặng ở bước 3 và trừ sai ở bước 4; đúng là thiếu 670, mỗi tuần để dành 50 → 14 tuần. |
| 26 | s00147#2 | FAIL (wrong_answer) | không | sai | khớp Cộng sai tổng tiền hàng thành 180 (đúng là 190), sau giảm 10% còn 171, thối 79. |
| 27 | s00141#2 | PASS (ok) | có | đúng | khớp Tính đúng các bước và ra 32 tuần. |
| 28 | s00131#3 | PASS (ok) | có | sai | **PASS nhưng lập luận sai** Phép trừ ở bước 3 bị sai (414 - 3 - 72 = 340, đúng là 339), dù làm tròn lên vẫn ra 29. |
| 29 | s00129#3 | PASS (ok) | có | đúng | khớp Tính đúng số hạc thiếu (52) và số giờ cần thêm (8), dù ghi chú cuối viết trunc 7.43. |
| 30 | s00112#0 | PASS (ok) | có | đúng | khớp Tính đúng số trứng còn lại (89) và số hộp tối thiểu (15), bỏ qua nhiễu. |

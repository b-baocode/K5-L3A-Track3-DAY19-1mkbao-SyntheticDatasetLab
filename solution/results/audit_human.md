# Phiếu kiểm tay (chấm mù)

30 lượt lấy ngẫu nhiên từ `data/rollouts.jsonl` (seed 2026), một nửa verifier cho PASS, một nửa FAIL, đã trộn thứ tự.
Không mở `audit_human_key.json` trước khi chấm xong.

Với mỗi mẫu, điền sau dấu hai chấm:
- **TỰ GIẢI:** đáp số bạn tự tính từ đề (số nguyên)
- **MODEL ĐÚNG:** `có` / `không`: đáp số cuối cùng của model có đúng không
- **LẬP LUẬN:** `đúng` / `sai` / `bỏ qua`: các bước của model có hợp lý không
- **GHI CHÚ:** tuỳ ý

Xong thì chạy `python audit_human.py score`.

---

## Mẫu 01

**Đề:** Cửa hàng của Thảo có 119 quả trứng. Buổi sáng nhập thêm 6 khay, mỗi khay 30 quả. Khi dỡ hàng có 8 quả bị vỡ phải bỏ đi. Buổi chiều bán được 99 quả. Hôm đó trời mưa, nhiệt độ khoảng 19 độ C. Số trứng còn lại được xếp vào các hộp, mỗi hộp chứa tối đa 8 quả. Hỏi cần ít nhất bao nhiêu hộp?

**Model trả lời:**

```text
Bài toán: Cửa hàng của Thảo có 119 quả trứng. Buổi sáng nhập thêm 6 khay, mỗi khay 30 quả. Khi dỡ hàng có 8 quả bị vỡ phải bỏ đi. Buổi chiều bán được 99 quả. Hôm đó trời mưa, nhiệt độ khoảng 19 độ C. Số trứng còn lại được xếp vào các hộp, mỗi hộp chứa tối đa 8 quả. Hỏi cần ít nhất bao nhiêu hộp?

Bước 1: Tính số quả trứng đã nhập vào.
24 quả (6 khay × 30 quả/ khay) đã nhập vào
ANSWER: 24

Bước 2: Tính số quả trứng còn lại sau khi nhập và bán ra.
119 quả trứng ban đầu + 24 quả + 24 quả = 167 quả
167 quả trứng - 99 quả bán ra = 68 quả
ANSWER: 68

Bước 3: Tính số hộp cần để đựng số trứng còn lại, với mỗi hộp tối đa chứa 8 quả.
68 quả ÷ 8 quả/ hộp = 8 hộp...2 quả
ANSWER: 9

Hence, cần ít nhất 9 hộp để đựng số quả trứng còn lại. 

ANSWER: 9
```

TỰ GIẢI: 24
MODEL ĐÚNG: không
LẬP LUẬN: sai
GHI CHÚ: Sai ngay từ 6 × 30 = 24 (đúng là 180) và cộng thêm 24 lần nữa; tổng trứng đúng là 192 → 24 hộp.

---

## Mẫu 02

**Đề:** Cửa hàng của Mai có 96 quả trứng. Buổi sáng nhập thêm 5 khay, mỗi khay 12 quả. Khi dỡ hàng có 8 quả bị vỡ phải bỏ đi. Buổi chiều bán được 59 quả. Tuần trước Mai cũng đã đi chợ 5 lần. Số trứng còn lại được xếp vào các hộp, mỗi hộp chứa tối đa 6 quả. Hỏi cần ít nhất bao nhiêu hộp?

**Model trả lời:**

```text
Bài toán: Mai có 96 quả trứng. Buổi sáng nhập thêm 5 khay, mỗi khay 12 quả. Khi dỡ hàng có 8 quả bị vỡ phải bỏ đi. Buổi chiều bán được 59 quả. Tuần trước Mai cũng đã đi chợ 5 lần. Số trứng còn lại được xếp vào các hộp, mỗi hộp chứa tối đa 6 quả. Hỏi cần ít nhất bao nhiêu hộp?

Bước 1: Tính số quả trứng nhập thêm vào buổi sáng: 
   5 khay × 12 quả/khay = 60 quả

Bước 2: Tính số quả trứng còn lại sau khi nhập và dỡ hàng:
   96 quả + 60 quả - 8 quả = 148 quả

Bước 3: Tính số quả trứng còn lại sau khi bán:
   148 quả - 59 quả = 89 quả

Bước 4: Tính tổng số quả trứng từ tuần trước: 
   5 lần × 89 quả = 445 quả

Bước 5: Tính tổng số quả trứng cần xếp vào các hộp:
   445 quả + 89 quả = 534 quả

Bước 6: Tính số hộp cần sử dụng để xếp số quả trứng này:
   534 quả ÷ 6 quả/hộp = 89 hộp (xấp xỉ, vì số hộp không thể chia hết cho số quả, cần số lớn nhất)

Bước 7: Vì 89 quả không thể chia hết cho 6, cần một hộp sẽ chứa ít nhất 1 quả hơn. Do đó, số hộp cần dùng là 90.

ANSWER: 90
```

TỰ GIẢI: 15
MODEL ĐÚNG: không
LẬP LUẬN: sai
GHI CHÚ: Bị nhiễu bởi "đi chợ 5 lần tuần trước", tự nhân thêm rồi cộng dồn thành 534 trứng; trứng còn lại đúng là 89 → 15 hộp.

---

## Mẫu 03

**Đề:** Phúc mua 6 cuốn truyện giá 23 nghìn đồng mỗi cuốn, 6 cái thước giá 10 nghìn đồng mỗi cái, 6 cây bút giá 3 nghìn đồng mỗi cây. Ngoài ra Phúc mua thêm một gói kẹo giá 4 nghìn đồng. Cửa hàng giảm 20% trên tổng hóa đơn. Tuần trước Phúc cũng đã đi chợ 4 lần. Phúc đưa 200 nghìn đồng. Hỏi Phúc được thối lại bao nhiêu nghìn đồng?

**Model trả lời:**

```text
Bài toán: Phúc mua 6 cuốn truyện giá 23 nghìn đồng mỗi cuốn, 6 cái thước giá 10 nghìn đồng mỗi cái, 6 cây bút giá 3 nghìn đồng mỗi cây. Ngoài ra Phúc mua thêm một gói kẹo giá 4 nghìn đồng. Cửa hàng giảm 20% trên tổng hóa đơn. Tuần trước Phúc cũng đã đi chợ 4 lần. Phúc đưa 200 nghìn đồng. Hỏi Phúc được thối lại bao nhiêu nghìn đồng?

Bước 1: Tính tổng tiền của truyện:
6 cuốn × 23 nghìn đồng/cuốn = 138 nghìn đồng

Bước 2: Tính tổng tiền của thước:
6 cái × 10 nghìn đồng/cái = 60 nghìn đồng

Bước 3: Tính tổng tiền của bút:
6 cây × 3 nghìn đồng/cây = 18 nghìn đồng

Bước 4: Tổng tiền của kẹo:
1 gói × 4 nghìn đồng/gói = 4 nghìn đồng

Bước 5: Tổng hóa đơn ban đầu:
138 nghìn đồng + 60 nghìn đồng + 18 nghìn đồng + 4 nghìn đồng = 220 nghìn đồng

Bước 6: Giảm giá 20%:
220 nghìn đồng × 20% = 44 nghìn đồng
220 nghìn đồng - 44 nghìn đồng = 176 nghìn đồng

Bước 7: Phúc đưa 200 nghìn đồng, Phúc được trả lại:
200 nghìn đồng - 176 nghìn đồng = 24 nghìn đồng

ANSWER: 24
```

TỰ GIẢI: 24
MODEL ĐÚNG: có
LẬP LUẬN: đúng
GHI CHÚ: Tính chính xác và bỏ qua thông tin nhiễu.

---

## Mẫu 04

**Đề:** Minh mua 4 cây bút giá 9 nghìn đồng mỗi cây, 6 cái thước giá 5 nghìn đồng mỗi cái, 3 hộp màu giá 39 nghìn đồng mỗi hộp. Ngoài ra Minh mua thêm một gói kẹo giá 7 nghìn đồng. Cửa hàng giảm 10% trên tổng hóa đơn. Nhà Minh cách trường 22 km. Minh đưa 250 nghìn đồng. Hỏi Minh được thối lại bao nhiêu nghìn đồng?

**Model trả lời:**

```text
Bài toán: Minh mua 4 cây bút giá 9 nghìn đồng mỗi cây, 6 cái thước giá 5 nghìn đồng mỗi cái, 3 hộp màu giá 39 nghìn đồng mỗi hộp. Ngoài ra Minh mua thêm một gói kẹo giá 7 nghìn đồng. Cửa hàng giảm 10% trên tổng hóa đơn. Nhà Minh cách trường 22 km. Minh đưa 250 nghìn đồng. Hỏi Minh được thối lại bao nhiêu nghìn đồng?

Bước 1: Tính tổng tiền cho các mặt hàng:
- Bút: 4 x 9 = 36 nghìn đồng
- Chiếc thước: 6 x 5 = 30 nghìn đồng
- Hộp màu: 3 x 39 = 117 nghìn đồng
- Gói kẹo: 7 nghìn đồng
Tổng tiền là: 36 + 30 + 117 + 7 = 180 nghìn đồng

Bước 2: Áp dụng giảm giá 10% cho tổng tiền: 
10% của 180 = 0.10 x 180 = 18 nghìn đồng
Tiền sau khi giảm giá là: 180 - 18 = 162 nghìn đồng

Bước 3: Hỏi Minh còn thừa bao nhiêu tiền:
- Minh đưa: 250 nghìn đồng
- Tiền sau khi giảm giá: 162 nghìn đồng
Hai số này khác nhau là: 250 - 162 = 88 nghìn đồng

ANSWER: 88
```

TỰ GIẢI: 79
MODEL ĐÚNG: không
LẬP LUẬN: sai
GHI CHÚ: Cộng sai tổng tiền hàng (36 + 30 + 117 + 7 = 180, đúng là 190), sau giảm 10% còn 171, thối 79.

---

## Mẫu 05

**Đề:** Minh muốn mua một chiếc xe đạp giá 850 nghìn đồng. Minh đã có 120 nghìn đồng. Bà tặng Minh thêm 60 nghìn đồng. Mỗi tuần Minh để dành 60 nghìn đồng nhưng phải tiêu 10 nghìn đồng tiền gửi xe. Minh năm nay học lớp 4. Hỏi sau ít nhất bao nhiêu tuần thì Minh đủ tiền mua xe?

**Model trả lời:**

```text
Bài toán: Minh muốn mua một chiếc xe đạp giá 850 nghìn đồng. Minh đã có 120 nghìn đồng. Bà tặng Minh thêm 60 nghìn đồng. Mỗi tuần Minh để dành 60 nghìn đồng nhưng phải tiêu 10 nghìn đồng tiền gửi xe. Minh năm nay học lớp 4. Hỏi sau ít nhất bao nhiêu tuần thì Minh đủ tiền mua xe?

Bước 1: Tính tổng số tiền Minh đã có:
120 nghìn đồng + 60 nghìn đồng = 180 nghìn đồng

Bước 2: Tính số tiền Minh cần thêm:
850 nghìn đồng - 180 nghìn đồng = 670 nghìn đồng

Bước 3: Tính số tiền Minh tiết kiệm mỗi tuần:
60 nghìn đồng (để dành) - 10 nghìn đồng (tiêu tiền gửi xe) = 50 nghìn đồng mỗi tuần

Bước 4: Tính số tuần cần để tiết kiệm đủ 670 nghìn đồng:
670 nghìn đồng ÷ 50 nghìn đồng/ tuần = 13,4 tuần

Bước 5: Thanh lý số tuần:
Lý giải: Sau 13 tuần, Minh sẽ có 50 × 13 = 650 nghìn đồng. Minh còn 20 nghìn đồng thiếu. Mở tuần tiếp theo Minh sẽ có thêm 60 nghìn đồng và đủ số tiền. 

ANSWER: 14
```

TỰ GIẢI: 14
MODEL ĐÚNG: có
LẬP LUẬN: đúng
GHI CHÚ: Lập luận và đáp số đúng; từ "Thanh lý" ở bước 5 hơi lạ nhưng ý giải thích hợp lý.

---

## Mẫu 06

**Đề:** Năm nay Phúc 10 tuổi, mẹ hơn Phúc 34 tuổi. Hôm đó trời mưa, nhiệt độ khoảng 18 độ C. Hỏi sau bao nhiêu năm nữa thì tuổi mẹ gấp 3 lần tuổi Phúc?

**Model trả lời:**

```text
Bài toán: Năm nay Phúc 10 tuổi, mẹ hơn Phúc 34 tuổi. Hôm đó trời mưa, nhiệt độ khoảng 18 độ C. Hỏi sau bao nhiêu năm nữa thì tuổi mẹ gấp 3 lần tuổi Phúc?

Bước 1: Hiểu rõ tuổi Phúc hiện tại là 10 tuổi và mẹ Phúc hơn Phúc 34 tuổi. Điều này nghĩa là tuổi mẹ hiện tại là 10 + 34 = 44 tuổi.

Bước 2: Gọi x là số năm nữa từ hiện tại. Vậy sau x năm, tuổi của Phúc sẽ là 10 + x, và tuổi của mẹ sẽ là 44 + x. Chúng ta cần tìm x để mẹ gấp 3 lần tuổi Phúc: 
44 + x = 3(10 + x)

Bước 3: Giải phương trình: 
44 + x = 30 + 3x
44 - 30 = 3x - x
14 = 2x
x = 7

Bước 4: THêm 7 năm nữa, tuổi mẹ sẽ là 44 + 7 = 51 tuổi, và tuổi Phúc sẽ là 10 + 7 = 17 tuổi. Điều này đúng với yêu cầu đề bài: 51 = 3 × 17

ANSWER: 7
```

TỰ GIẢI: 7
MODEL ĐÚNG: có
LẬP LUẬN: đúng
GHI CHÚ: Giải phương trình và kiểm tra lại chính xác.

---

## Mẫu 07

**Đề:** Mỗi giờ Vy gấp được 7 con hạc giấy, Minh gấp được 4 con. Hai bạn cùng gấp trong 5 giờ. Nhà Vy cách trường 6 km. Sau đó 5 con bị rách phải bỏ đi. Lớp cần 102 con. Phần còn lại một mình Vy gấp tiếp. Hỏi Vy cần gấp thêm ít nhất bao nhiêu giờ?

**Model trả lời:**

```text
Bài toán: Mỗi giờ Vy gấp được 7 con hạc giấy, Minh gấp được 4 con. Hai bạn cùng gấp trong 5 giờ. Nhà Vy cách trường 6 km. Sau đó 5 con bị rách phải bỏ đi. Lớp cần 102 con. Phần còn lại một mình Vy gấp tiếp. Hỏi Vy cần gấp thêm ít nhất bao nhiêu giờ?

Bước 1: Số lượng hạc mà Vy và Minh gấp được trong 5 giờ là:
   Vy: 7 con/giờ × 5 giờ = 35 con
   Minh: 4 con/giờ × 5 giờ = 20 con
   Tổng: 35 + 20 = 55 con

Bước 2: Sau khi bỏ đi 5 con hạc, tổng số hạc còn lại là:
   55 - 5 = 50 con

Bước 3: Số lượng hạc cần gấp là 102 con - số lượng hạc còn lại là 50 con:
   102 - 50 = 52 con

Bước 4: Giả sử Vy gấp hạc một mình, tốc độ gấp của Vy là 7 con/giờ. Số giờ cần gấp để gấp 52 con là:
   52 ÷ 7 ≈ 7.43 giờ

Bước 5: Vì số giờ phải là số nguyên và phải.ceil lên số giờ, số giờ cần gấp là:
   ceil(7.43) = 8 giờ

ANSWER: 8
```

TỰ GIẢI: 8
MODEL ĐÚNG: có
LẬP LUẬN: đúng
GHI CHÚ: Bỏ qua nhiễu 6 km, tính đúng số hạc thiếu (52) và làm tròn lên 8 giờ.

---

## Mẫu 08

**Đề:** Lan muốn mua một chiếc xe đạp giá 660 nghìn đồng. Lan đã có 70 nghìn đồng. Bà tặng Lan thêm 50 nghìn đồng. Mỗi tuần Lan để dành 45 nghìn đồng nhưng phải tiêu 10 nghìn đồng tiền gửi xe. Hôm đó trời mưa, nhiệt độ khoảng 15 độ C. Hỏi sau ít nhất bao nhiêu tuần thì Lan đủ tiền mua xe?

**Model trả lời:**

```text
Bài toán: Lan muốn mua một chiếc xe đạp giá 660 nghìn đồng. Lan đã có 70 nghìn đồng. Bà tặng Lan thêm 50 nghìn đồng. Mỗi tuần Lan để dành 45 nghìn đồng nhưng phải tiêu 10 nghìn đồng tiền gửi xe. Hôm đó trời mưa, nhiệt độ khoảng 15 độ C. Hỏi sau ít nhất bao nhiêu tuần thì Lan đủ tiền mua xe?

Bước 1: Tính số tiền Lan đã có ban đầu và thêm từ bà và được tặng.
   Số tiền ban đầu Lan có: 70 nghìn đồng
   Bà tặng Lan: 50 nghìn đồng
   Tổng số tiền Lan có: 70 + 50 = 120 nghìn đồng
   
Bước 2: Tính số tiền Lan kiếm được mỗi tuần sau khi tiêu tiền gửi xe.
   Số tiền Lan kiếm được mỗi tuần: 45 nghìn đồng - 10 nghìn đồng = 35 nghìn đồng
   
Bước 3: Tính số tiền Lan cần để đủ tiền mua xe.
   Giá xe đạp: 660 nghìn đồng
   Tổng số tiền Lan có: 120 nghìn đồng
   Số tiền Lan cần: 660 - 120 = 540 nghìn đồng
   
Bước 4: Tính số tuần Lan cần để đủ tiền mua xe.
   Số tiền Lan cần: 540 nghìn đồng
   Số tiền Lan kiếm được mỗi tuần: 35 nghìn đồng
   Số tuần cần để đủ tiền: 540 ÷ 35 ≈ 15,43
   
Bước 5: Vì Lan không thể làm tròn tuần, nên Lan cần 16 tuần để đủ tiền mua xe.
ANSWER: 16
```

TỰ GIẢI: 16
MODEL ĐÚNG: có
LẬP LUẬN: đúng
GHI CHÚ: Bỏ qua nhiễu thời tiết, tính đúng số tuần cần tiết kiệm.

---

## Mẫu 09

**Đề:** Mỗi giờ Minh gấp được 12 con hạc giấy, Hoa gấp được 15 con. Hai bạn cùng gấp trong 6 giờ. Nhà Minh cách trường 15 km. Sau đó 4 con bị rách phải bỏ đi. Lớp cần 170 con. Phần còn lại một mình Minh gấp tiếp. Hỏi Minh cần gấp thêm ít nhất bao nhiêu giờ?

**Model trả lời:**

```text
Bài toán: 
Mỗi giờ Minh gấp được 12 con hạc giấy, Hoa gấp được 15 con. Hai bạn cùng gấp trong 6 giờ. Nhà Minh cách trường 15 km. Sau đó 4 con bị rách phải bỏ đi. Lớp cần 170 con. Phần còn lại một mình Minh gấp tiếp. Hỏi Minh cần gấp thêm ít nhất bao nhiêu giờ?

Bước 1: Tính số lượng hạc giấy mà Minh và Hoa gấp được trong 6 giờ.
   - Minh gấp: 12 con/giờ × 6 giờ = 72 con
   - Hoa gấp: 15 con/giờ × 6 giờ = 90 con
   - TỔNG: 72 + 90 = 162 con

Bước 2: Bỏ đi 4 con hạc vì bị rách.
   - Số lượng còn lại: 162 - 4 = 158 con

Bước 3: Lớp cần 170 con, còn lại 158 con, nên cần thêm:
   - Số lượng cần gấp: 170 - 158 = 12 con

Bước 4: Tính số giờ cần để Minh gấp thêm số lượng hạc còn thiếu.
   - Minh gấp được: 12 con/giờ
   - Thời gian cần gấp thêm: 12 con ÷ 12 con/giờ = 1 giờ

ANSWER: 1
```

TỰ GIẢI: 1
MODEL ĐÚNG: có
LẬP LUẬN: đúng
GHI CHÚ: Tính đúng số hạc còn thiếu (12) và số giờ Minh cần thêm (1).

---

## Mẫu 10

**Đề:** Quân mua 2 hộp màu giá 27 nghìn đồng mỗi hộp, 2 quyển vở giá 10 nghìn đồng mỗi quyển, 4 cây bút giá 5 nghìn đồng mỗi cây. Ngoài ra Quân mua thêm một gói kẹo giá 2 nghìn đồng. Cửa hàng giảm 25% trên tổng hóa đơn. Quân năm nay học lớp 3. Quân đưa 100 nghìn đồng. Hỏi Quân được thối lại bao nhiêu nghìn đồng?

**Model trả lời:**

```text
Bài toán: Quân mua 2 hộp màu giá 27 nghìn đồng mỗi hộp, 2 quyển vở giá 10 nghìn đồng mỗi quyển, 4 cây bút giá 5 nghìn đồng mỗi cây. Ngoài ra Quân mua thêm một gói kẹo giá 2 nghìn đồng. Cửa hàng giảm 25% trên tổng hóa đơn. Quân năm nay học lớp 3. Quân đưa 100 nghìn đồng. Hỏi Quân được thối lại bao nhiêu nghìn đồng?

Bước 1: Tính tổng giá của 2 hộp màu:
2 × 27 = 54 nghìn đồng

Bước 2: Tính tổng giá của 2 quyển vở:
2 × 10 = 20 nghìn đồng

Bước 3: Tính tổng giá của 4 cây bút:
4 × 5 = 20 nghìn đồng

Bước 4: Tổng giá của gói kẹo:
1 × 2 = 2 nghìn đồng

Bước 5: Tổng giá hóa đơn trước khi giảm giá:
54 + 20 + 20 + 2 = 96 nghìn đồng

Bước 6: Tính số tiền sau khi giảm giá 25%:
96 × 0.75 = 72 nghìn đồng

Bước 7: Quân đưa 100 nghìn đồng:
100 - 72 = 28 nghìn đồng

ANSWER: 28
```

TỰ GIẢI: 28
MODEL ĐÚNG: có
LẬP LUẬN: đúng
GHI CHÚ: Tính đúng các bước và bỏ qua nhiễu.

---

## Mẫu 11

**Đề:** Mỗi giờ Hoa gấp được 14 con hạc giấy, Vy gấp được 9 con. Hai bạn cùng gấp trong 2 giờ. Hoa năm nay học lớp 3. Sau đó 2 con bị rách phải bỏ đi. Lớp cần 91 con. Phần còn lại một mình Hoa gấp tiếp. Hỏi Hoa cần gấp thêm ít nhất bao nhiêu giờ?

**Model trả lời:**

```text
Bài toán: 
- Hoa mỗi giờ gấp được 14 con
- Vy mỗi giờ gấp được 9 con
- Hai bạn cùng gấp trong 2 giờ
- Sau đó bỏ đi 2 con bị rách
- Lớp cần 91 con
- Phần còn lại một mình Hoa gấp tiếp
Hỏi Hoa cần gấp thêm ít nhất bao nhiêu giờ?

Bước 1: Tính số con hạc giấy cả hai cùng gấp được trong 2 giờ.
Bước 2: Bớt đi 2 con bị rách.
Bước 3: Tính số con cần gấp thêm để đủ 91 con.
Bước 4: Tính số giờ cần gấp thêm để gấp đủ số con còn lại.

ANSWER: <Giờ cần gấp thêm của Hoa>
```

TỰ GIẢI: 4
MODEL ĐÚNG: không
LẬP LUẬN: bỏ qua
GHI CHÚ: Chỉ nêu dàn ý các bước mà không tính ra số cụ thể (47 ÷ 14 ≈ 3,36 → 4 giờ).

---

## Mẫu 12

**Đề:** Cửa hàng của Nam có 187 quả trứng. Buổi sáng nhập thêm 4 khay, mỗi khay 24 quả. Khi dỡ hàng có 3 quả bị vỡ phải bỏ đi. Buổi chiều bán được 185 quả. Hôm đó trời mưa, nhiệt độ khoảng 28 độ C. Số trứng còn lại được xếp vào các hộp, mỗi hộp chứa tối đa 15 quả. Hỏi cần ít nhất bao nhiêu hộp?

**Model trả lời:**

```text
Bài toán: Cửa hàng của Nam có 187 quả trứng. Buổi sáng nhập thêm 4 khay, mỗi khay 24 quả. Khi dỡ hàng có 3 quả bị vỡ phải bỏ đi. Buổi chiều bán được 185 quả. Hôm đó trời mưa, nhiệt độ khoảng 28 độ C. Số trứng còn lại được xếp vào các hộp, mỗi hộp chứa tối đa 15 quả. Hỏi cần ít nhất bao nhiêu hộp?

Bước 1: Tính số quả trứng Nam đã mua vào buổi sáng.
2 × 24 = 48
Bước 2: Thêm số quả trứng mua vào số quả trứng ban đầu.
187 + 48 = 235
Bước 3: Bớt số quả trứng vì quả bị vỡ.
235 - 3 = 232
Bước 4: Bớt số quả trứng sau khi bán.
232 - 185 = 47
Bước 5: Tính số hộp cần thiết để chứa số quả trứng còn lại.
232 ÷ 15 = 15 (hộp) với phần dư 7
Để chứa 7 quả dư thừa, cần thêm một hộp nữa.
Bước 6: Tổng số hộp cần thiết.
15 + 1 = 16

ANSWER: 16
```

TỰ GIẢI: 7
MODEL ĐÚNG: không
LẬP LUẬN: sai
GHI CHÚ: Nhân sai 2 × 24 = 48 (đúng là 4 × 24 = 96), trừ bán ra 47 nhưng lại chia 232 ÷ 15; trứng còn lại đúng là 95 → 7 hộp.

---

## Mẫu 13

**Đề:** Cửa hàng của Thảo có 84 quả trứng. Buổi sáng nhập thêm 8 khay, mỗi khay 24 quả. Khi dỡ hàng có 5 quả bị vỡ phải bỏ đi. Buổi chiều bán được 69 quả. Hôm đó trời mưa, nhiệt độ khoảng 18 độ C. Số trứng còn lại được xếp vào các hộp, mỗi hộp chứa tối đa 9 quả. Hỏi cần ít nhất bao nhiêu hộp?

**Model trả lời:**

```text
Bài toán: Cửa hàng của Thảo có 84 quả trứng. Buổi sáng nhập thêm 8 khay, mỗi khay 24 quả. Khi dỡ hàng có 5 quả bị vỡ phải bỏ đi. Buổi chiều bán được 69 quả. Hôm đó trời mưa, nhiệt độ khoảng 18 độ C. Số trứng còn lại được xếp vào các hộp, mỗi hộp chứa tối đa 9 quả. Hỏi cần ít nhất bao nhiêu hộp?

Bước 1: Tính số quả trứng sau khi nhập buổi sáng:
2 × 24 = 48 (5 khay mỗi khay 24 quả)
84 + 48 = 132 (Số quả trứng ban đầu cộng thêm số quả trứng nhập)
Bước 2: Khi dỡ hàng có 5 quả bị vỡ:
132 - 5 = 127
Bước 3: Bán được 69 quả buổi chiều:
127 - 69 = 58
Bước 4: Thật hiện tại có bao nhiêu quả trứng?
58 quả
Bước 5: Tính số hộp cần để đựng 58 quả trứng, mỗi hộp chứa tối đa 9 quả:
58 ÷ 9 = 6 (hộp) dư 4 quả
ANSWER: 7
```

TỰ GIẢI: 23
MODEL ĐÚNG: không
LẬP LUẬN: sai
GHI CHÚ: Nhân sai 2 × 24 = 48 (đúng là 8 × 24 = 192), trứng còn lại đúng là 202 → 23 hộp.

---

## Mẫu 14

**Đề:** Mỗi giờ Tuấn gấp được 5 con hạc giấy, Thảo gấp được 14 con. Hai bạn cùng gấp trong 5 giờ. Tuấn năm nay học lớp 3. Sau đó 3 con bị rách phải bỏ đi. Lớp cần 141 con. Phần còn lại một mình Tuấn gấp tiếp. Hỏi Tuấn cần gấp thêm ít nhất bao nhiêu giờ?

**Model trả lời:**

```text
Bài toán: Mỗi giờ Tuấn gấp được 5 con hạc giấy, Thảo gấp được 14 con. Hai bạn cùng gấp trong 5 giờ. Tuấn năm nay học lớp 3. Sau đó 3 con bị rách phải bỏ đi. Lớp cần 141 con. Phần còn lại một mình Tuấn gấp tiếp. Hỏi Tuấn cần gấp thêm ít nhất bao nhiêu giờ?

Bước 1: Tuấn và Thảo cùng gấp trong 5 giờ: 5 giờ * (5 + 14) con/hours = 125 con

Bước 2: Sau khi bị rách 3 con: 125 - 3 = 122 con

Bước 3: Lớp cần 141 con: 141 - 122 = 19 con

Bước 4: Tuấn gấp 19 con trong x giờ: 5 * x ≤ 19
Tìm x: x ≥ 19 / 5
x ≥ 4 (so sánh 4 với số nguyên kế tiếp, x = 4)

Bước 5: Phần còn lại Tuấn gấp trong 4 giờ: 19 con

Bước 6: Tính số con Tuấn cần gấp mỗi giờ: 19 con / 4 giờ = 4.75 con/hour

Bước 7: Tính số giờ Tuấn cần gấp tiếp: 19 / 4.75 ≈ 4 giờ

Bước 8: Tổng số giờ: 4 (đã gấp) + 4 (còn gấp) = 8 giờ

ANSWER: 8
```

TỰ GIẢI: 10
MODEL ĐÚNG: không
LẬP LUẬN: sai
GHI CHÚ: Nhân sai 5 × (5 + 14) = 125 (đúng là 95) và diễn giải rối/sai ở các bước sau; thiếu 49 con → 10 giờ.

---

## Mẫu 15

**Đề:** Phúc mua 6 cuốn truyện giá 26 nghìn đồng mỗi cuốn, 5 cái thước giá 9 nghìn đồng mỗi cái, 6 hộp màu giá 59 nghìn đồng mỗi hộp. Ngoài ra Phúc mua thêm một gói kẹo giá 1 nghìn đồng. Cửa hàng giảm 50% trên tổng hóa đơn. Phúc năm nay học lớp 6. Phúc đưa 400 nghìn đồng. Hỏi Phúc được thối lại bao nhiêu nghìn đồng?

**Model trả lời:**

```text
Bài toán: Phúc mua 6 cuốn truyện giá 26 nghìn đồng mỗi cuốn, 5 cái thước giá 9 nghìn đồng mỗi cái, 6 hộp màu giá 59 nghìn đồng mỗi hộp. Ngoài ra Phúc mua thêm một gói kẹo giá 1 nghìn đồng. Cửa hàng giảm 50% trên tổng hóa đơn. Phúc năm nay học lớp 6. Phúc đưa 400 nghìn đồng. Hỏi Phúc được thối lại bao nhiêu nghìn đồng?

Bước 1: Tính tổng giá của các sản phẩm:
6 × 26 + 5 × 9 + 6 × 59 + 1 = 156 + 45 + 354 + 1 = 556 nghìn đồng

Bước 2: Tính số tiền sau khi giảm giá:
556 × 50% = 278 nghìn đồng

Bước 3: Tính số tiền Phúc được thối lại:
400 - 278 = 122 nghìn đồng

ANSWER: 122
```

TỰ GIẢI: 122
MODEL ĐÚNG: có
LẬP LUẬN: đúng
GHI CHÚ: Tính đúng tổng tiền, giảm 50% và tiền thối lại.

---

## Mẫu 16

**Đề:** Cửa hàng của Nam có 187 quả trứng. Buổi sáng nhập thêm 4 khay, mỗi khay 24 quả. Khi dỡ hàng có 3 quả bị vỡ phải bỏ đi. Buổi chiều bán được 185 quả. Hôm đó trời mưa, nhiệt độ khoảng 28 độ C. Số trứng còn lại được xếp vào các hộp, mỗi hộp chứa tối đa 15 quả. Hỏi cần ít nhất bao nhiêu hộp?

**Model trả lời:**

```text
Bài toán: Cửa hàng của Nam có 187 quả trứng. Buổi sáng nhập thêm 4 khay, mỗi khay 24 quả. Khi dỡ hàng có 3 quả bị vỡ phải bỏ đi. Buổi chiều bán được 185 quả. Hôm đó trời mưa, nhiệt độ khoảng 28 độ C. Số trứng còn lại được xếp vào các hộp, mỗi hộp chứa tối đa 15 quả. Hỏi cần ít nhất bao nhiêu hộp?

Bước 1: Tổng số quả trứng sau khi nhập mới:
2 × 24 = 48
187 + 48 = 235 quả

Bước 2: Sau khi bán ra và bỏ đi 3 quả, còn lại số quả:
235 - 3 = 232 quả

Bước 3: Tính số quả cần xếp vào các hộp:
232 - 185 = 47 quả

Bước 4: Số hộp cần để xếp 47 quả:
47 ÷ 15 = 3 hộp (truncated, vì không thể có 3.5 hộp)

Bước 5: Tổng hộp cần bao gồm các hộp chứa số quả đã bán ra (185 quả) và các hộp chứa số quả còn lại (47 quả):
185 ÷ 15 = 12 hộp (truncated)
Với 185 - 15 × 12 = 5 quả không cần thêm vào số hộp

Tổng hộp cần:
12 + 1 = 13 (vì 5 quả cần thêm vào một hộp khác)

ANSWER: 13
```

TỰ GIẢI: 7
MODEL ĐÚNG: không
LẬP LUẬN: sai
GHI CHÚ: Nhân sai 2 × 24 = 48 và gộp cả trứng đã bán ở bước 5; trứng còn lại đúng là 95 → 7 hộp.

---

## Mẫu 17

**Đề:** Mỗi giờ Vy gấp được 7 con hạc giấy, Minh gấp được 4 con. Hai bạn cùng gấp trong 5 giờ. Nhà Vy cách trường 6 km. Sau đó 5 con bị rách phải bỏ đi. Lớp cần 102 con. Phần còn lại một mình Vy gấp tiếp. Hỏi Vy cần gấp thêm ít nhất bao nhiêu giờ?

**Model trả lời:**

```text
Bài toán: Mỗi giờ Vy gấp được 7 con hạc giấy, Minh gấp được 4 con. Hai bạn cùng gấp trong 5 giờ. Nhà Vy cách trường 6 km. Sau đó 5 con bị rách phải bỏ đi. Lớp cần 102 con. Phần còn lại một mình Vy gấp tiếp. Hỏi Vy cần gấp thêm ít nhất bao nhiêu giờ?

Bước 1: Khoảng thời gian Vy và Minh gấp hạc trong 5 giờ là: 5 × (7 + 4) = 5 × 11 = 55 con hạc.
Bước 2: Bỏ đi 5 con hạc: 55 - 5 = 50 con hạc còn lại.
Bước 3: Lớp cần tổng cộng 102 con hạc, còn lại 50 con, cần thêm: 102 - 50 = 52 con hạc.
Bước 4: Mỗi giờ Vy gấp 7 con, cần thêm thời gian: 52 ÷ 7 ≈ 7.43 giờ.
Bước 5: Truncate số thập phân, vì không thể gấp 7 con trong phần thập phân, Vy cần gấp thêm 8 giờ để hoàn thành.

ANSWER: 8
```

TỰ GIẢI: 8
MODEL ĐÚNG: có
LẬP LUẬN: đúng
GHI CHÚ: Tính và ra đáp án 8 đúng (bước 5 viết nhầm "Truncate" nhưng làm tròn lên đúng).

---

## Mẫu 18

**Đề:** Hùng muốn mua một chiếc xe đạp giá 1030 nghìn đồng. Hùng đã có 150 nghìn đồng. Bà tặng Hùng thêm 80 nghìn đồng. Mỗi tuần Hùng để dành 40 nghìn đồng nhưng phải tiêu 15 nghìn đồng tiền gửi xe. Tuần trước Hùng cũng đã đi chợ 9 lần. Hỏi sau ít nhất bao nhiêu tuần thì Hùng đủ tiền mua xe?

**Model trả lời:**

```text
Bài toán: Hùng muốn mua một chiếc xe đạp giá 1030 nghìn đồng. Hùng đã có 150 nghìn đồng. Bà tặng Hùng thêm 80 nghìn đồng. Mỗi tuần Hùng để dành 40 nghìn đồng nhưng phải tiêu 15 nghìn đồng tiền gửi xe. Tuần trước Hùng cũng đã đi chợ 9 lần. Hỏi sau ít nhất bao nhiêu tuần thì Hùng đủ tiền mua xe?

Bước 1: Tính số tiền Hùng có lúc đầu:
150 nghìn đồng + 80 nghìn đồng = 230 nghìn đồng

Bước 2: Tính số tiền Hùng còn thiếu để mua chiếc xe:
1030 nghìn đồng - 230 nghìn đồng = 800 nghìn đồng

Bước 3: Tính số tiền Hùng tiết kiệm mỗi tuần sau khi trừ chi phí tiền gửi xe:
40 nghìn đồng (tiết kiệm mỗi tuần) - 15 nghìn đồng (tiền gửi xe) = 25 nghìn đồng (tiết kiệm mỗi tuần)

Bước 4: Tính số tuần Hùng cần để có số tiền đủ mua xe:
800 nghìn đồng / 25 nghìn đồng/ tuần = 32 tuần (đối với trường hợp không tính tuần đầu tiên)

Bước 5: Vì Hùng đã có 1 tuần để tiết kiệm tiền, nên cần cộng thêm 1 tuần.
32 tuần + 1 tuần = 33 tuần

ANSWER: 33
```

TỰ GIẢI: 32
MODEL ĐÚNG: không
LẬP LUẬN: sai
GHI CHÚ: Chia đúng 800 ÷ 25 = 32 tuần nhưng bước 5 lại tự cộng thêm 1 tuần thành 33.

---

## Mẫu 19

**Đề:** Mỗi giờ Quân gấp được 12 con hạc giấy, Mai gấp được 11 con. Hai bạn cùng gấp trong 6 giờ. Nhà Quân cách trường 12 km. Sau đó 3 con bị rách phải bỏ đi. Lớp cần 145 con. Phần còn lại một mình Quân gấp tiếp. Hỏi Quân cần gấp thêm ít nhất bao nhiêu giờ?

**Model trả lời:**

```text
Bài toán: Mỗi giờ Quân gấp được 12 con hạc giấy, Mai gấp được 11 con. Hai bạn cùng gấp trong 6 giờ. Nhà Quân cách trường 12 km. Sau đó 3 con bị rách phải bỏ đi. Lớp cần 145 con. Phần còn lại một mình Quân gấp tiếp. Hỏi Quân cần gấp thêm ít nhất bao nhiêu giờ?

Bước 1: Khi Quân và Mai cùng gấp trong 6 giờ, tổng số hạc giấy là (12 + 11) × 6 = 102 con.
Bước 2: Sau khi bỏ đi 3 con, còn lại 102 - 3 = 99 con.
Bước 3: Nhà Quân cách trường 12 km, trong đó phần còn lại 99 con phải gấp trong nhà. Mỗi con hạc giấy cần gấp ở nhà, nên thời gian gấp là: 12 km / 1 con hạc = 12 km/h.
Bước 4: Thời gian Quân cần gấp 99 con là: 99 km / 12 km/h = 8.25 giờ.

Lớp cần tổng cộng 145 con, nên thời gian gấp còn lại là: 145 - 99 = 46 con.
Bước 5: Thời gian Quân cần gấp 46 con: 46 km / 12 km/h = 3.8333 giờ (hoặc gần đúng 3 giờ 50 phút 20 giây).

Bước 6: Thời gian gấp còn lại của Quân là 8.25 + 3.8333 = 12.0833 giờ (hoặc gần 12 giờ 5 phút 20 giây).

Bước 7: Quân cần gấp tiếp ít nhất: 0.0833 giờ (hoặc 0 giờ 5 phút 20 giây).

ANSWER: 0
```

TỰ GIẢI: 1
MODEL ĐÚNG: không
LẬP LUẬN: sai
GHI CHÚ: Nhân sai (12 + 11) × 6 = 102 (đúng là 138), biến 12 km thành tốc độ/quãng đường và ra 0; thiếu 10 con → 1 giờ.

---

## Mẫu 20

**Đề:** Mỗi giờ Linh gấp được 15 con hạc giấy, Minh gấp được 15 con. Hai bạn cùng gấp trong 4 giờ. Hôm đó trời mưa, nhiệt độ khoảng 22 độ C. Sau đó 8 con bị rách phải bỏ đi. Lớp cần 135 con. Phần còn lại một mình Linh gấp tiếp. Hỏi Linh cần gấp thêm ít nhất bao nhiêu giờ?

**Model trả lời:**

```text
Bài toán: Mỗi giờ An gấp được 15 con hạc giấy, Minh gấp được 15 con. Hai bạn cùng gấp trong 4 giờ. Sau đó 8 con bị rách phải bỏ đi. Lớp cần 135 con. An cần gấp thêm ít nhất bao nhiêu giờ?

Bước 1: Tính số con hạc Linh và Minh gấp trong 4 giờ: 15 (Linh) + 15 (Minh) = 30 con/giờ. Tổng số con trong 4 giờ: 30 × 4 = 120 con.
Bước 2: Bớt đi số con bị rách: 120 - 8 = 112 con.
Bước 3: Tổng số cần gấp 135 con, nhưng chỉ cần 112 con, nên chưa cần gấp thêm: 135 - 112 = 23 con.
Bước 4: Tính số giờ cần gấp thêm: 23 ÷ 15 ≈ 1.53 giờ.
ANSWER: 2
```

TỰ GIẢI: 2
MODEL ĐÚNG: có
LẬP LUẬN: đúng
GHI CHÚ: Tính đúng số hạc thiếu (23) và số giờ gấp thêm (2), dù tên nhân vật ở đầu câu trả lời bị đổi thành An.

---

## Mẫu 21

**Đề:** Năm nay Phúc 10 tuổi, mẹ hơn Phúc 34 tuổi. Hôm đó trời mưa, nhiệt độ khoảng 18 độ C. Hỏi sau bao nhiêu năm nữa thì tuổi mẹ gấp 3 lần tuổi Phúc?

**Model trả lời:**

```text
Bài toán: Năm nay Phúc 10 tuổi, mẹ hơn Phúc 34 tuổi. Hôm đó trời mưa, nhiệt độ khoảng 18 độ C. Hỏi sau bao nhiêu năm nữa thì tuổi mẹ gấp 3 lần tuổi Phúc?

Bước 1: Tính tuổi mẹ hiện tại. Mẹ của Phúc 34 tuổi hơn Phúc, nên mẹ hiện tại là 10 + 34 = 44 tuổi.
Bước 2: Cho phép x là số năm nữa từ nay đến khi tuổi mẹ gấp 3 lần tuổi Phúc. Khi đó, mẹ sẽ có tổng số tuổi là 44 + x và Phúc sẽ là 10 + x. Ta có phương trình: 44 + x = 3(10 + x)
Bước 3: Giải phương trình: 44 + x = 30 + 3x
           44 - 30 = 3x - x
           14 = 2x
           x = 7
ANSWER: 7
```

TỰ GIẢI: 7
MODEL ĐÚNG: có
LẬP LUẬN: đúng
GHI CHÚ: Giải đúng phương trình tuổi và bỏ qua nhiễu.

---

## Mẫu 22

**Đề:** Năm nay Linh 3 tuổi, mẹ hơn Linh 22 tuổi. Tuần trước Linh cũng đã đi chợ 6 lần. Hỏi sau bao nhiêu năm nữa thì tuổi mẹ gấp 3 lần tuổi Linh?

**Model trả lời:**

```text
Bài toán: Năm nay Linh 3 tuổi, mẹ hơn Linh 22 tuổi. Tuần trước Linh cũng đã đi chợ 6 lần. Hỏi sau bao nhiêu năm nữa thì tuổi mẹ gấp 3 lần tuổi Linh?

Bước 1: Tính tuổi của mẹ năm nay. Nếu Linh 3 tuổi, và mẹ hơn Linh 22 tuổi, thì mẹ đang là 3 + 22 = 25 tuổi.

Bước 2: Tính tuổi của Linh 2 tuần trước. Nếu 6 lần đi chợ là 2 tuần (1 lần mỗi tuần), thì Linh 3 + (6/1) = 9 tuổi 2 tuần trước.

Bước 3: Tính tuổi của Linh hiện tại. Nếu 2 tuần trước Linh 9 tuổi, thì hiện tại Linh 9 + 2 = 11 tuổi.

Bước 4: Tính tuổi của mẹ hiện tại. Nếu mẹ 25 tuổi, thì hiện tại mẹ 25 + 11 = 36 tuổi.

Bước 5: Đặt điều kiện tuổi mẹ gấp 3 lần tuổi Linh. Nói cách khác, nếu mẹ tăng tuổi x lần, Linh tăng tuổi 1 lần, thì x sẽ là 36/x. Để điều kiện này thỏa mãn, x (tuổi mẹ) phải gấp 3 lần tuổi Linh. Đặt số năm cần tìm là x. Khi đó, sau x năm, tuổi của mẹ sẽ là 25 + x, và tuổi của Linh sẽ là 11 + x. Điều kiện trở thành: 25 + x = 3(11 + x). 

Bước 6: Giải phương trình:
25 + x = 33 + 3x
25 - 33 = 3x - x
-8 = 2x
x = -4 ( không phù hợp với bài toán, vì tuổi không thể âm)

Bước 7: Khắc phục sai sót:
Tuy nhiên, điều kiện x (tuổi cần tìm) phải làm cho tuổi mẹ gấp 3 lần tuổi Linh, nên ta phải giải phương trình 25 + x = 3(11 + x) lại. 

Kết quả:
25 + x = 33 + 3x
25 - 33 = 3x -
```

TỰ GIẢI: 8
MODEL ĐÚNG: không
LẬP LUẬN: sai
GHI CHÚ: Tự suy diễn "6 lần đi chợ là 2 tuần" làm tăng tuổi, giải ra số âm rồi dừng dang dở; đúng là 25 + x = 3(3 + x) → x = 8.

---

## Mẫu 23

**Đề:** Cửa hàng của Thảo có 144 quả trứng. Buổi sáng nhập thêm 9 khay, mỗi khay 30 quả. Khi dỡ hàng có 3 quả bị vỡ phải bỏ đi. Buổi chiều bán được 72 quả. Cửa hàng mở cửa từ 17 giờ sáng. Số trứng còn lại được xếp vào các hộp, mỗi hộp chứa tối đa 12 quả. Hỏi cần ít nhất bao nhiêu hộp?

**Model trả lời:**

```text
Bài toán: Cửa hàng của Thảo có 144 quả trứng. Buổi sáng nhập thêm 9 khay, mỗi khay 30 quả. Khi dỡ hàng có 3 quả bị vỡ phải bỏ đi. Buổi chiều bán được 72 quả. Cửa hàng mở cửa từ 17 giờ sáng. Số trứng còn lại được xếp vào các hộp, mỗi hộp chứa tối đa 12 quả. Hỏi cần ít nhất bao nhiêu hộp?

Bước 1: Tính số quả trứng sau khi nhập và dỡ hàng
24 × 9 = 216 quả trứng
216 - 3 = 213 quả trứng

Bước 2: Tính số quả trứng còn lại sau khi bán
213 - 72 = 141 quả trứng

Bước 3: Tính số hộp cần dùng để chứa số quả trứng còn lại
141 ÷ 12 = 11 hộp ... 9 quả
Tuy nhiên, số quả trứng chưa được chia hết cho 12 nên cần thêm một hộp để chứa số quả dư đó.
ANSWER: 12
```

TỰ GIẢI: 29
MODEL ĐÚNG: không
LẬP LUẬN: sai
GHI CHÚ: Tính thiếu trứng ban đầu (144) và nhân sai khay trứng (24 × 9 thay vì 9 × 30); trứng còn lại đúng là 339 → 29 hộp.

---

## Mẫu 24

**Đề:** Cửa hàng của Nam có 187 quả trứng. Buổi sáng nhập thêm 4 khay, mỗi khay 24 quả. Khi dỡ hàng có 3 quả bị vỡ phải bỏ đi. Buổi chiều bán được 185 quả. Hôm đó trời mưa, nhiệt độ khoảng 28 độ C. Số trứng còn lại được xếp vào các hộp, mỗi hộp chứa tối đa 15 quả. Hỏi cần ít nhất bao nhiêu hộp?

**Model trả lời:**

```text
Bài toán: Cửa hàng của Nam có 187 quả trứng. Buổi sáng nhập thêm 4 khay, mỗi khay 24 quả. Khi dỡ hàng có 3 quả bị vỡ phải bỏ đi. Buổi chiều bán được 185 quả. Hôm đó trời mưa, nhiệt độ khoảng 28 độ C. Số trứng còn lại được xếp vào các hộp, mỗi hộp chứa tối đa 15 quả. Hỏi cần ít nhất bao nhiêu hộp?

Bước 1: Tính số quả trứng Nam đã mua:
2 × 24 = 48 quả
Bước 2: Tính số quả trứng Nam có sau khi mua:
187 + 48 = 235 quả
Bước 3: Tính số quả trứng còn lại sau khi bán:
235 - 185 = 50 quả
Bước 4: Tính số hộp cần để đựng số quả trứng còn lại:
50 ÷ 15 = 3 hộp... 5 quả (trên 15 quả)
ANSWER: 4
```

TỰ GIẢI: 7
MODEL ĐÚNG: không
LẬP LUẬN: sai
GHI CHÚ: Nhân sai 2 × 24 = 48 và quên trừ 3 quả vỡ; trứng còn lại đúng là 95 → 7 hộp.

---

## Mẫu 25

**Đề:** Minh muốn mua một chiếc xe đạp giá 850 nghìn đồng. Minh đã có 120 nghìn đồng. Bà tặng Minh thêm 60 nghìn đồng. Mỗi tuần Minh để dành 60 nghìn đồng nhưng phải tiêu 10 nghìn đồng tiền gửi xe. Minh năm nay học lớp 4. Hỏi sau ít nhất bao nhiêu tuần thì Minh đủ tiền mua xe?

**Model trả lời:**

```text
Bài toán: Minh muốn mua một chiếc xe đạp giá 850 nghìn đồng. Minh đã có 120 nghìn đồng. Bà tặng Minh thêm 60 nghìn đồng. Mỗi tuần Minh để dành 60 nghìn đồng nhưng phải tiêu 10 nghìn đồng tiền gửi xe. Minh năm nay học lớp 4. Hỏi sau ít nhất bao nhiêu tuần thì Minh đủ tiền mua xe?

Bước 1: Tính tổng số tiền Minh có ban đầu: 
120 nghìn đồng + 60 nghìn đồng = 180 nghìn đồng

Bước 2: Tính tổng số tiền cần thiết để mua xe đạp:
850 nghìn đồng - 180 nghìn đồng = 670 nghìn đồng

Bước 3: Tính số tiền Minh còn thiếu để đủ tiền mua xe:
670 nghìn đồng - 60 nghìn đồng (bà tặng) = 610 nghìn đồng

Bước 4: Tính số tiền Minh mỗi tuần phải kiếm thêm để đủ mua xe:
610 nghìn đồng - 10 nghìn đồng (tiền gửi xe mỗi tuần) = 600 nghìn đồng

Bước 5: Tính số tuần Minh phải đợi để kiếm đủ tiền mua xe:
600 nghìn đồng : 60 nghìn đồng/tuần = 10 tuần

ANSWER: 10
```

TỰ GIẢI: 14
MODEL ĐÚNG: không
LẬP LUẬN: sai
GHI CHÚ: Trừ thêm 60 nghìn bà tặng ở bước 3 và trừ sai ở bước 4; đúng là thiếu 670, mỗi tuần để dành 50 → 14 tuần.

---

## Mẫu 26

**Đề:** Minh mua 4 cây bút giá 9 nghìn đồng mỗi cây, 6 cái thước giá 5 nghìn đồng mỗi cái, 3 hộp màu giá 39 nghìn đồng mỗi hộp. Ngoài ra Minh mua thêm một gói kẹo giá 7 nghìn đồng. Cửa hàng giảm 10% trên tổng hóa đơn. Nhà Minh cách trường 22 km. Minh đưa 250 nghìn đồng. Hỏi Minh được thối lại bao nhiêu nghìn đồng?

**Model trả lời:**

```text
Bài toán: Minh mua 4 cây bút giá 9 nghìn đồng mỗi cây, 6 cái thước giá 5 nghìn đồng mỗi cái, 3 hộp màu giá 39 nghìn đồng mỗi hộp. Ngoài ra Minh mua thêm một gói kẹo giá 7 nghìn đồng. Cửa hàng giảm 10% trên tổng hóa đơn. Nhà Minh cách trường 22 km. Minh đưa 250 nghìn đồng. Hỏi Minh được thối lại bao nhiêu nghìn đồng?

Bước 1: Tính tổng tiền cho các sản phẩm
4 cây bút × 9 nghìn đồng/cây = 36 nghìn đồng
6 cái thước × 5 nghìn đồng/cái = 30 nghìn đồng
3 hộp màu × 39 nghìn đồng/hộp = 117 nghìn đồng
1 gói kẹo × 7 nghìn đồng/gói = 7 nghìn đồng
Tổng tiền hàng = 36 + 30 + 117 + 7 = 180 nghìn đồng

Bước 2: Tính giảm giá
Giảm giá = 180 nghìn đồng × 10% = 18 nghìn đồng

Bước 3: Tính tiền sau khi giảm giá
Tiền sau khi giảm = 180 nghìn đồng - 18 nghìn đồng = 162 nghìn đồng

Bước 4: Tính số tiền được thối lại khi đi mua sắm
Nhà Minh đưa 250 nghìn đồng, còn phải thanh toán 162 nghìn đồng.
Số tiền được thối lại = 250 nghìn đồng - 162 nghìn đồng = 88 nghìn đồng

ANSWER: 88
```

TỰ GIẢI: 79
MODEL ĐÚNG: không
LẬP LUẬN: sai
GHI CHÚ: Cộng sai tổng tiền hàng thành 180 (đúng là 190), sau giảm 10% còn 171, thối 79.

---

## Mẫu 27

**Đề:** Hùng muốn mua một chiếc xe đạp giá 1030 nghìn đồng. Hùng đã có 150 nghìn đồng. Bà tặng Hùng thêm 80 nghìn đồng. Mỗi tuần Hùng để dành 40 nghìn đồng nhưng phải tiêu 15 nghìn đồng tiền gửi xe. Tuần trước Hùng cũng đã đi chợ 9 lần. Hỏi sau ít nhất bao nhiêu tuần thì Hùng đủ tiền mua xe?

**Model trả lời:**

```text
Bài toán: Hùng muốn mua một chiếc xe đạp giá 1030 nghìn đồng. Hùng đã có 150 nghìn đồng. Bà tặng Hùng thêm 80 nghìn đồng. Mỗi tuần Hùng để dành 40 nghìn đồng nhưng phải tiêu 15 nghìn đồng tiền gửi xe. Tuần trước Hùng cũng đã đi chợ 9 lần. Hỏi sau ít nhất bao nhiêu tuần thì Hùng đủ tiền mua xe?

Bước 1: Tính số tiền Hùng đã có ngay lúc bắt đầu:
150 + 80 = 230 nghìn đồng

Bước 2: Tính số tiền Hùng có thể tích luỹ mỗi tuần:
40 - 15 = 25 nghìn đồng mỗi tuần

Bước 3: Tính số tiền Hùng cần để đủ tiền mua xe:
1030 - 230 = 800 nghìn đồng

Bước 4: Tính số tuần cần để tích luỹ đủ tiền mua xe:
800 / 25 = 32 tuần (truncated lên 32 vì số tuần phải là số nguyên)

ANSWER: 32
```

TỰ GIẢI: 32
MODEL ĐÚNG: có
LẬP LUẬN: đúng
GHI CHÚ: Tính đúng các bước và ra 32 tuần.

---

## Mẫu 28

**Đề:** Cửa hàng của Thảo có 144 quả trứng. Buổi sáng nhập thêm 9 khay, mỗi khay 30 quả. Khi dỡ hàng có 3 quả bị vỡ phải bỏ đi. Buổi chiều bán được 72 quả. Cửa hàng mở cửa từ 17 giờ sáng. Số trứng còn lại được xếp vào các hộp, mỗi hộp chứa tối đa 12 quả. Hỏi cần ít nhất bao nhiêu hộp?

**Model trả lời:**

```text
Bài toán: 
Cửa hàng của Thảo có 144 quả trứng. Buổi sáng nhập thêm 9 khay, mỗi khay 30 quả. Khi dỡ hàng có 3 quả bị vỡ phải bỏ đi. Buổi chiều bán được 72 quả. Cửa hàng mở cửa từ 17 giờ sáng. Số trứng còn lại được xếp vào các hộp, mỗi hộp chứa tối đa 12 quả. Hỏi cần ít nhất bao nhiêu hộp?

Bước 1: Tính số quả trứng nhập thêm: 9 × 30 = 270 quả
Bước 2: Cộng số quả trứng ban đầu và số quả trứng nhập thêm: 144 + 270 = 414 quả
Bước 3: Bớt số quả trứng sau khi dỡ và sau khi bán: 414 - 3 - 72 = 340 quả
Bước 4: Lấy tổng số trứng còn lại chia cho số trứng mỗi hộp để tính số hộp cần: 340 ÷ 12 = 28.333...
Bước 5: Vì số hộp phải là số nguyên và số trứng còn lại không thể chia hết cho số trứng mỗi hộp, cần sử dụng số hộp lớn nhất mà không quá số trứng còn lại, nên cần số hộp là 29 (lấy số thập phân của số hộp và cộng thêm 1 nếu lớn hơn 0).

ANSWER: 29
```

TỰ GIẢI: 29
MODEL ĐÚNG: có
LẬP LUẬN: sai
GHI CHÚ: Phép trừ ở bước 3 bị sai (414 - 3 - 72 = 340, đúng là 339), dù làm tròn lên vẫn ra 29.

---

## Mẫu 29

**Đề:** Mỗi giờ Vy gấp được 7 con hạc giấy, Minh gấp được 4 con. Hai bạn cùng gấp trong 5 giờ. Nhà Vy cách trường 6 km. Sau đó 5 con bị rách phải bỏ đi. Lớp cần 102 con. Phần còn lại một mình Vy gấp tiếp. Hỏi Vy cần gấp thêm ít nhất bao nhiêu giờ?

**Model trả lời:**

```text
Bài toán: Mỗi giờ Vy gấp được 7 con hạc giấy, Minh gấp được 4 con. Hai bạn cùng gấp trong 5 giờ. Nhà Vy cách trường 6 km. Sau đó 5 con bị rách phải bỏ đi. Lớp cần 102 con. Phần còn lại một mình Vy gấp tiếp. Hỏi Vy cần gấp thêm ít nhất bao nhiêu giờ?

Bước 1: Vy gấp trong 5 giờ là: 7 x 5 = 35 con
Bước 2: Minh gấp trong 5 giờ là: 4 x 5 = 20 con
Bước 3: Tổng số hạc Vy và Minh gấp được là: 35 + 20 = 55 con
Bước 4: Trong đó 5 con bị rách, phần còn lại là: 55 - 5 = 50 con
Bước 5: Cần gấp thêm 102 - 50 = 52 con
Bước 6: Hòn số này cần gấp thêm thời gian: 52 / 7 = 7.43 giờ. Do đó, cần thêm 8 giờ (trunc 7.43) để gấp số lượng còn lại

ANSWER: 8
```

TỰ GIẢI: 8
MODEL ĐÚNG: có
LẬP LUẬN: đúng
GHI CHÚ: Tính đúng số hạc thiếu (52) và số giờ cần thêm (8), dù ghi chú cuối viết trunc 7.43.

---

## Mẫu 30

**Đề:** Cửa hàng của Mai có 96 quả trứng. Buổi sáng nhập thêm 5 khay, mỗi khay 12 quả. Khi dỡ hàng có 8 quả bị vỡ phải bỏ đi. Buổi chiều bán được 59 quả. Tuần trước Mai cũng đã đi chợ 5 lần. Số trứng còn lại được xếp vào các hộp, mỗi hộp chứa tối đa 6 quả. Hỏi cần ít nhất bao nhiêu hộp?

**Model trả lời:**

```text
Bài toán: Cửa hàng của Mai có 96 quả trứng. Buổi sáng nhập thêm 5 khay, mỗi khay 12 quả. Khi dỡ hàng có 8 quả bị vỡ phải bỏ đi. Buổi chiều bán được 59 quả. Tuần trước Mai cũng đã đi chợ 5 lần. Số trứng còn lại được xếp vào các hộp, mỗi hộp chứa tối đa 6 quả. Hỏi cần ít nhất bao nhiêu hộp?

Bước 1: Tính số quả trứng sau khi nhập hàng buổi sáng
2. 5 × 12 = 60
3. 96 + 60 = 156

Bước 2: Tính số quả trứng sau khi bỏ đi 8 quả
4. 156 - 8 = 148

Bước 3: Tính số quả trứng sau khi bán hàng buổi chiều
5. 148 - 59 = 89

Bước 4: Tính số lượng hộp cần sử dụng, xem xét việc mỗi hộp tối đa chứa 6 quả
6. 89 ÷ 6 = 14 R 5
7. Cần ít nhất 15 hộp (trong đó 14 hộp chứa 6 quả và 1 hộp chứa 5 quả)

ANSWER: 15
```

TỰ GIẢI: 15
MODEL ĐÚNG: có
LẬP LUẬN: đúng
GHI CHÚ: Tính đúng số trứng còn lại (89) và số hộp tối thiểu (15), bỏ qua nhiễu.

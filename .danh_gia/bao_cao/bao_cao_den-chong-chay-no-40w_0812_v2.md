# ĐÁNH GIÁ: Bai_den-chong-chay-no-40w.md

Kết luận: ĐẠT. Tổng điểm: 98/100. Điểm chờ người dùng: 0. Điểm tính ngưỡng: 98/100 (cần từ 95). Vòng: 2
(phieu_duyet: DAT, điểm 98/100, lỗi bắt buộc 0, chế độ kiem-lai)

| Tiêu chí | Điểm | Nhận xét ngắn |
|---|---|---|
| Intent | 15/15 | Sapo đã có câu "bài giúp bạn..."; FAQ mới trả lời câu hỏi thật của phòng ắc quy |
| Dữ liệu | 24/25 | Kính, 120 lm/W, IEC đã ổn; "hydro thuộc IIC" chưa có nguồn trong CSV tiêu chuẩn |
| EEAT | 15/15 | Nêu IEC 60079-1/-7/-10-1 đúng tieu_chuan_da_kiem.csv, phần C đã sửa |
| Thương hiệu | 15/15 | Giữ nguyên |
| Giọng văn | 15/15 | FAQ IP65 trùng ý đã thay |
| Cấu trúc và SEO | 14/15 | Tên file ảnh dòng 159 còn "lap-dung-lap-sai" |

Heading FAQ đổi theo outline đã lưu 08/12 (khớp outline). Máy báo "heading đã đổi" chỉ vì mục FAQ; các heading khác không đổi, đã đọc lại toàn bài.

## Vấn đề lần trước
- I2 sapo thiếu lợi ích (dòng 17): đã sửa.
- D9 "kính cường lực" (dòng 123): đã sửa (kính hoặc nắp che theo chứng nhận model, hỏi hãng).
- E3 IEC và phần C: đã sửa (60079-1 cho d, 60079-7 cho e, 60079-10-1 cho Zone, khớp CSV; không kèm năm, không nêu TCVN). Đối chiếu 4.000 lm: nêu 120 lm/W của trang hãng 2M, giữ mức thận trọng 100 lm/W, hợp lý và đã ghi ở phần C.
- G2 FAQ IP65 lặp: đã sửa (FAQ phòng ắc quy).
- S7 mô tả ảnh: sửa chưa đủ. Alt và mô tả đã bỏ vật liệu và "đúng/sai", nhưng tên file dòng 159 vẫn `dau-cap-chong-no-lap-dung-lap-sai-den-40w.jpg`.
- S12 câu kết H2 (dòng 143, 157): đã sửa.

So với lần trước: 94 -> 98, lý do chính: 6 mục nên sửa đã xử lý, còn 2 điểm trừ nhẹ.

## 1. Lỗi bắt buộc sửa
Không có.

## 2. Nên sửa (không chặn đăng)
- [D9, dòng 181 FAQ ắc quy và dòng 56] "Hydro thuộc nhóm IIC" là đúng theo kiến thức ngành (IEC 60079-20-1), nhưng chưa có trong tieu_chuan_da_kiem.csv và phần C không nêu nguồn. Gợi ý: mở trang IEC 60079-20-1 (hoặc nguồn tương đương), thêm vào CSV rồi ghi ở phần C. Không cần đổi câu trong bài. (-1 dữ liệu)
- [S7, dòng 159] Tên file ảnh còn "lap-dung-lap-sai". Sửa: `dau-cap-vao-bo-den-chong-no-40w-nhin-gan.jpg` (cập nhật cả anh.json nếu có). (-1 cấu trúc)

## 2b. Cần người dùng quyết định
Không có điểm mới. Phần C mục 8 (slug trùng bài 4077, báo giá, model, mức "kinh nghiệm phổ biến") giữ nguyên.

## 3. Kết quả kiểm tra cơ học
0 lỗi, 1 cảnh báo (dòng 177: 28.800 đồng, dương tính giả: tiền điện giả định 0,04 x 12 x 30 x 2.000 = 28.800, tính lại đúng). Phép tính 4.800 / 1.920 = 2,5 thành 3 đèn không đổi, giá trị 120 lm/W chỉ nêu làm bối cảnh, không đổi ví dụ.

## 4. Chưa kiểm tra được
- "Hydro thuộc IIC": WebFetch Wikipedia không có thông tin; dựa trên kiến thức ngành (đúng theo IEC 60079-20-1), chưa mở nguồn. Xếp nên sửa, không chặn.
- 120 lm/W của 2M-EXL8230-40 và 2M-EXI8189-40: tin lời ghi chú người sửa, chưa mở lại trang hãng.
- Văn bản SERP chưa lưu (kiểm chép bài chưa chạy).

## 5. Điểm làm tốt
- Sửa đúng từng điểm vòng 1, không làm hỏng phần cũ; ví dụ tính vẫn khớp Knowledge 8.2.
- FAQ phòng ắc quy khớp bullet "hydro" dòng 56 và dòng 111 (IIC dùng được cho IIA, IIB), có lưu ý nhóm khí do thiết kế xác nhận.
- Phần C ghi rõ nguồn IEC và cách đối chiếu 4.000 lm, giữ mức thận trọng.

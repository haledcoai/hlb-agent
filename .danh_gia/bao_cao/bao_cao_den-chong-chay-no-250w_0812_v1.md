# ĐÁNH GIÁ: Bai_den-chong-chay-no-250w.md

Kết luận: CẦN SỬA. Tổng điểm: 94/100. Điểm chờ người dùng: 0. Điểm tính ngưỡng: 94/100 (cần từ 95). Vòng: 1
Kết luận script: CAN_SUA (điểm 94/100, lỗi bắt buộc 0; vòng 1)

| Tiêu chí | Điểm | Nhận xét ngắn |
|---|---|---|
| Intent | 15/15 | Sapo, trả lời nhanh 59 từ, đúng intent |
| Dữ liệu | 23/25 | Soho, Crown khớp trang; phép tính đúng; ngày đọc lệch, cấp T chưa mở nguồn |
| EEAT | 14/15 | "kinh nghiệm phổ biến" chưa nguồn |
| Thương hiệu | 15/15 | |
| Giọng văn | 13/15 | Lặp quang thông, mục IP yếu |
| Cấu trúc | 14/15 | Heading khớp outline, FAQ cuối; 1 mô tả ảnh |

## Checklist
- Intent 5/5. Dữ liệu: chưa đạt D3 (ngày), D5 (cấp T). EEAT: chưa đạt E4. Thương hiệu 6/6 (T4 không áp dụng). Giọng văn: chưa đạt G1, G2. Cấu trúc: chưa đạt S7.

## 1. Lỗi bắt buộc sửa
Không có.

## 2. Nên sửa (agent chính tự sửa)
- [dòng 82, 136, bảng 156; dòng 46 và 60] Ý "thay quang thông trên nhãn" nhắc 3 lần; "Soho/Crown không phải trang hãng, HLB không phân phối" nhắc ở 46 và 60. Giữ ở ví dụ tính (136) và bảng; bỏ câu cuối dòng 82 hoặc rút còn "xem ví dụ bên dưới"; dòng 60 bỏ. (-1 giong_van, G2)
- [dòng 28, 134] "Đây là kinh nghiệm phổ biến", "Theo kinh nghiệm thiết kế phổ biến" chưa có nguồn. Bỏ cụm này, viết thẳng lý do kỹ thuật (ít bộ thì ít điểm đấu nối, đổi lại sàn dễ tối hơn). (-1 eeat, E4)
- [dòng 46, 216-217] Ghi "đọc ngày 25/11/2026" nhưng người sửa đã mở lại trang Soho 07-08/12 và phần C mục 1 ghi vậy. Đổi ngày ở B và C thành ngày mở lại. (-1 du_lieu, D3)
- [FAQ câu 2, dòng 200] T4 135 độ C, T6 85 độ C chưa có nguồn mở (đã kiểm nhóm khí IIA/IIB/IIC và khí đại diện: khớp). Mở trang IEC 60079-0 hoặc TCVN 10888-0, thêm vào `tieu_chuan_da_kiem.csv`, rồi giữ câu. Không dùng placeholder. (-1 du_lieu, D5)
- [dòng 113-114] Bullet "Khu trong nhà, khô" không đưa khuyến nghị; "Thép và hợp kim nhôm có thể hợp hoặc không" mơ hồ. Viết: IP65 đủ cho trong nhà khô, bụi; ngoài trời, bồn bể nên chọn IP66 trở lên và nhờ hãng nêu vật liệu thân, gioăng. (-1 giong_van, G1)
- [dòng 117] Ảnh ghi "chịu tia nước": không nhìn thấy được. Đổi thành "Mặt cắt minh họa vỏ đèn chống nổ với gioăng ở nắp, chữ số IP65 ghi trên nhãn". (-1 cau_truc, S7)

## 2b. Cần người dùng quyết
- [C mục 8.2] Giữ nhắc Soho và Crown Extra hay bỏ vì HLB không bán. Không trừ điểm.

## 3. Kiểm tra cơ học
Script 0 lỗi, 1 cảnh báo: dòng 68 "FL1EX-250W" không có trong CSV HLB. Dương tính giả: là mẫu Soho của đơn vị khác, HLB không bán.

## 4. Chưa kiểm tra được
- Cấp nhiệt độ T4 135, T6 85 độ C: không mở được nguồn công khai nào trong phiên.
- Bài top SERP chưa lưu văn bản, chưa kiểm chép bài.

## 5. Điểm làm tốt
- Soho (250W, 320/330 mm, IP65, 24 tháng, giá Liên hệ) và Crown (80-130 USD, Ex d e mb IIC T6, IP66, vùng 1, 2, 21, 22) khớp trang nguồn.
- Ví dụ kho 20 x 30 m đúng: 214.286 lm, 8 bộ (2.000W) hoặc 12 bộ (1.800W), MF 0,7 có lý do, có lưu ý DIALux.
- Heading khớp outline, FAQ là H2 cuối, kết bài kèm CTA ngay trước FAQ; bỏ sạch placeholder thông số.

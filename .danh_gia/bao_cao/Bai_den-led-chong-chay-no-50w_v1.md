# ĐÁNH GIÁ vòng 1: Bai_den-led-chong-chay-no-50w.md
Kết luận: CẦN SỬA. 90/100, tính ngưỡng 91 (cần 95).

## 1. Lỗi bắt buộc
- [D9, dòng 55 và 188] "Khi tư vấn cho kho nhỏ, chúng tôi hay gặp trần 4-6 m" / "chúng tôi hay gặp trần 4-6 m dùng 50W": kinh nghiệm HLB không có nguồn. Sửa dòng 55: "Với kho nhỏ, trần 4-6 m là mức quen dùng cho 50W, không phải quy định." Dòng 188: "Với kho nhỏ, trần 4-6 m là mức quen dùng cho 50W. Mức này chỉ là kinh nghiệm phổ biến: chiều cao hợp lý phải theo độ rọi cần đạt tại sàn."

## 2. Nên sửa
- [dòng 119, 161, 196] Cách nói cấp T dễ hiểu nhầm. Gợi ý: "Nhiệt độ bề mặt tối đa của cấp T (T4 là 135°C, T6 là 85°C) phải thấp hơn nhiệt độ tự cháy của chất trong khu." Dòng 161: "Chọn đèn T4 (bề mặt tới 135°C) cho khu có chất tự cháy dưới mức đó." Trị số T vẫn [CẦN KIỂM TRA] theo IEC 60079 (placeholder dòng 111).
- [dòng 80] MF 0,8 chưa nêu lý do cho kho hóa chất, sơn, hơi bụi bám kính. Thêm câu "MF lấy 0,8 cho kho sạch, kho nhiều bụi hoặc hơi bám kính nên lấy thấp hơn và số đèn tăng theo"; đổi MF thì tính lại bảng bằng Python.
- [dòng 25, 79, 97] Ba khẳng định chưa nguồn: "Đây là dạng gặp nhiều nhất ở mức 50W" (bỏ hoặc ghi "theo các trang bán hàng"); dòng 79 đổi thành "ước tính thấp hơn đèn nhà xưởng thường vì kính và vỏ dày"; dòng 97 đổi thành "Có thể chọn 4 đèn 50W thay vì 2 đèn 100W vì ánh sáng đều hơn và còn sáng khi một đèn hỏng".
- [dòng 51, 117] Giải thích "vùng nguy hiểm", "vùng khí 1" ở lần đầu, ví dụ: "Vùng nguy hiểm là cách chia khu theo mức thường xuyên có khí, hơi, bụi cháy (vùng 0, 1, 2 với khí)."
- [FAQ 182-184, 186-188] FAQ 3 lặp dòng 160; FAQ 4 lặp dòng 55, 65. FAQ 3 chuyển góc khác (vì sao đèn IP66 thường không dùng được khi có hơi cháy: vỏ chịu nổ, mặt ghép); FAQ 4 bớt lặp (dẫn tới ví dụ tính, bỏ chi tiết 40W/100W). Giữ nguyên câu hỏi H3 FAQ.
- [dòng 129] Ảnh "Cấu tạo vỏ, kính và gioăng" nhưng đoạn H3 không nói về gioăng: thêm một câu về gioăng kín ở dòng 127 hoặc bỏ "gioăng" khỏi chú thích, alt, tên file.
- [E3, D10] Chưa lưu văn bản bài top SERP (tools/nghien_cuu.py luu-serp); bài dựa "theo các trang bán hàng đang xếp hạng" (dòng 21, 41).

## 2b. Cần người dùng quyết định (không tự sửa)
- Quang thông 4.500 lm là ước tính, chưa có model 50W thật. (a) xác nhận model HLEP4-50W, HLEP2-50W, giá bài 3821; (b) cho model 50W Philips, Rạng Đông, Điện Quang kèm trang hãng; (c) giữ bài không nêu model. Gộp hay tách 40W chưa trả lời.

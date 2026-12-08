# ĐÁNH GIÁ: Bai_den-chong-chay-no-40w.md

Kết luận: CẦN SỬA. Tổng điểm: 94/100. Điểm chờ người dùng: 0. Điểm tính ngưỡng: 94/100 (cần từ 95). Vòng: 1
(phieu_duyet: CAN_SUA, điểm 94/100, lỗi bắt buộc 0)

| Tiêu chí | Điểm | Nhận xét ngắn |
|---|---|---|
| Intent | 14/15 | Sapo thiếu câu "bài giúp bạn gì" |
| Dữ liệu | 24/25 | Phép tính đúng; "kính phải là cường lực" chưa có nguồn |
| EEAT | 14/15 | Chưa dùng nguồn tiêu chuẩn đã kiểm (IEC 60079-1/-7/-10-1) |
| Thương hiệu | 15/15 | Đạt |
| Giọng văn | 14/15 | FAQ IP65 lặp thân bài |
| Cấu trúc và SEO | 13/15 | Ảnh ghi vật liệu, câu kết H2 thiếu |

## Checklist
- Intent: 4/5, chưa đạt I2
- Dữ liệu: 9/10, chưa đạt D9 (kính); D11 đạt
- EEAT: 3/4, chưa đạt E3
- Thương hiệu: 6/6 (T4, T6 không áp dụng)
- Giọng văn: 8/9, chưa đạt G2
- Cấu trúc và SEO: 10/12, chưa đạt S7, S12

## 1. Lỗi bắt buộc sửa
Không có.

## 2. Nên sửa
- [I2, dòng 17] Sapo 2 câu, không có câu cuối nói bài giúp bạn việc gì. Thêm: "Bài này giúp bạn chọn dạng đèn, đọc ký hiệu Ex và ước tính số bộ cho phòng nhỏ." (-1 intent)
- [D9, dòng 123] "Kính phải là kính cường lực" nói tuyệt đối, chưa có nguồn (có bộ Ex dùng nắp polycarbonate, chưa mở nguồn). Sửa: "Kính hoặc nắp che phải theo đúng chứng nhận của model; hỏi hãng loại kính, độ dày và tình trạng gioăng". Hoặc `[CẦN KIỂM TRA]` ở mục 4. (-1 dữ liệu)
- [E3, thân bài mục Ex và phần C ý 1] Phần C ghi "mã TCVN tương đương không quét được" nhưng tieu_chuan_da_kiem.csv đã có IEC 60079-1 (Ex d, TCVN 10888-1:2015, viết không kèm năm), IEC 60079-7 (Ex e), IEC 60079-10-1 (phân vùng). Nêu đúng phần IEC cho "d", "e" và phân vùng (Zone 1/2 chỉ nêu khi có nguồn), sửa lại câu ở C. Chưa có thông tin tham chiếu về thông số đèn 40W thực tế (quang thông, IP, nhóm Ex thường gặp) để đối chiếu ước tính 4.000 lm: người sửa cần tự quét trang hãng. (-1 eeat)
- [G2, dòng 179-181 so với 121, 151] FAQ "khác đèn IP65" lặp ý "IP không thay chống nổ" đã có ở mục IP và bullet lỗi đầu. Giữ bản ở mục Lỗi hay gặp, thay FAQ bằng câu hỏi thân bài chưa trả lời. (-1 giọng văn)
- [S7, dòng 125 và 159] Ảnh ghi vật liệu ("vỏ nhôm, kính cường lực") và "lắp đúng và lắp sai". Sửa chỉ tả điều nhìn thấy, ví dụ "Chi tiết vỏ, kính và gioăng của bộ đèn" và "Đầu cáp vào bộ đèn nhìn gần". Ảnh sơ đồ 3 đèn ở C đã ghi cần làm lại. (-1 cấu trúc)
- [S12, dòng 143] H2 "Cách chọn" kết ở đoạn giấy tờ, không dẫn sang "Lỗi hay gặp". Thêm câu: "Có đủ giấy tờ rồi, phần dưới nêu các lỗi hay làm mất mức chống nổ khi mua và lắp." Dòng 157 cũng nên đổi câu dẫn rỗng. (-1 cấu trúc)

## 2b. Cần người dùng quyết định
Không có điểm mới. Các mục ở phần C ý 8 (slug trùng bài 4077, báo giá, model) giữ nguyên.

## 3. Kết quả kiểm tra cơ học
0 lỗi, 1 cảnh báo (dòng 177: 28.800 đồng, dương tính giả vì là tiền điện giả định 2.000 đồng/kWh). Chưa lưu văn bản SERP (top 9 toàn trang sản phẩm).

## 4. Chưa kiểm tra được
- Thông số đèn 40W thực tế trên trang hãng (Rạng Đông CN01, Hoàng Phát LEPL-40T): link trang hãng trả 404 hoặc redirect lỗi, không đối chiếu được ước tính 4.000 lm và giá thị trường.
- Kính cường lực với nắp polycarbonate: dựa trí nhớ, xếp nên sửa.

## 5. Điểm làm tốt
- Phép tính đúng: 4.800 / 1.920 = 2,5 thành 3 đèn; 150 lux ra 4; 200 lux ra 5; 2,5 W/m²; MF 0,6 khớp bảng Knowledge 8.2 (sơn), ghi "ước tính", có lưu ý DIALux.
- Không placeholder, không thông số bịa; 5 link nội bộ mở được (HTTP 200); heading khớp outline; FAQ cuối, kết bài có CTA Zalo trước FAQ.

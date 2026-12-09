# Bước 1: Nghiên cứu SERP "đèn LED highbay chống cháy nổ"

Ngày kiểm tra: 09/12/2026. Nguồn: top Google Việt Nam qua SerpApi (`tools/nghien_cuu.py serp --luu`). Google chỉ trả 6 kết quả tự nhiên và 4 câu "Mọi người cũng hỏi". Văn bản 3 trang mở được lưu ở `serp/` (vikstars.com trả 404 khi tải trực tiếp, đã lấy tóm tắt qua trang cùng nhà sản xuất).

**Kết luận nhanh: VIET_BLOG, viết lại bài 3821** theo chỉ đạo người dùng ngày 09/12/2026 (giữ tuyến toplist 5 mức công suất, tăng số model, bổ sung ảnh).

## Top 6 Google VN

| # | Trang | Loại |
|---|---|---|
| 1-2 | vikstars.com, "Nhà máy & Nhà cung cấp Đèn Highbay Chống Cháy Nổ" (2 URL) | Trang nhà sản xuất Trung Quốc, bản tiếng Việt: dòng highbay 50W-300W, báo giá theo yêu cầu |
| 3 | facebook.com, bài đăng "Đèn Led Chiếu Sáng Phòng Chống Cháy Nổ 50w 100w 150w 200w" | Bài bán hàng trên mạng xã hội |
| 4 | denphucloc.com.vn, "Đèn LED nhà xưởng High Bay phòng nổ" | Trang sản phẩm một đơn vị bán (bảng 50-200W, giá, quang thông) |
| 5 | thanhdatled.com, "Đèn led nhà xưởng chống cháy nổ 150w" | Trang sản phẩm |
| 6 | vn.benweilighting.com, "Đèn LED High Bay Light chống cháy nổ" | Trang nhà sản xuất: 5 model 60-150W, ATEX, Zone 1, 2, 21, 22 |

Bài 3821 (denlednhaxuongcaocap.com) không có trong 6 kết quả nhưng xuất hiện ở truy vấn "haledco HLEP1 chống cháy nổ highbay" với tiêu đề SEO "TOP 5 công suất đèn LED highbay chống cháy nổ ATEX".

## 1. Search intent

Người tìm "đèn LED highbay chống cháy nổ" đã biết loại đèn (treo trần cao, vùng có khí, hơi, bụi cháy), cần **chọn mua**: xem model theo công suất, cấp chống nổ, IP và giá. Nhóm phụ là chủ xưởng đang thay đèn cao áp chống nổ cũ. Câu "Mọi người cũng hỏi" xoay quanh đèn LED có cháy không, giá đèn 150W, nơi mua giá rẻ.

## 2. Định dạng nội dung

- **Bằng chứng:** 0/6 là bài blog; 6/6 là trang nhà sản xuất, trang bán hàng hoặc bài đăng bán hàng. Google đang trả ý định mua.
- **Danh mục:** `python tools/danh_muc.py tim "chống cháy nổ"`: KHÔNG KHỚP. Website không bán đèn chống nổ (Knowledge mục 4), nên không chuyển Agent Danh mục được.
- **Định dạng chọn:** toplist theo công suất có thông số, giá tham khảo, cách chọn. Đúng tuyến bài 3821 đã có. Khả năng lên top 3 thấp vì SERP là trang bán hàng; góc có thể khác biệt: thông số mở từ trang hãng, ghi nguồn và ngày, bảng quy đổi công suất theo chiều cao, cách đọc nhãn Ex và IP.

## 3. Gộp hay tách

- **Gộp trong bài:** "đèn highbay chống nổ", "đèn highbay phòng nổ", "giá đèn highbay chống cháy nổ", các mức 100W và 150W (H2 theo công suất).
- **Tách bài riêng (đã có bài trên website):** 50W (bài 4082), 250W (bài 4098), 20W (bài 4069), 40W (bài 4077); đèn pha, đèn tuýp chống nổ, tiêu chuẩn Ex.

## 4. Kiểm tra trùng chủ đề trên website

Tìm bằng REST API `/wp-json/wp/v2/posts?search=chống cháy nổ` và `?search=highbay chống nổ`, ngày 09/12/2026.

- **Bài cũ cần viết lại:** 3821, `https://denlednhaxuongcaocap.com/tu-van/den-led-highbay-chong-chay-no/`, tiêu đề hiện tại "TOP 5 công suất đèn LED Highbay chống cháy nổ bán chạy". Đăng bản nháp bằng `--update 3821`.
- **Bài cùng nhóm cần tránh mâu thuẫn:** 4082 (50W), 4098 (250W, đã link về 3821 ở mục highbay), 3874 (100W), 3979 (bảng báo giá chống nổ, giá khác nhau), 3509 (khái niệm đèn chống nổ).
- Không có bài nào khác nhắm đúng "đèn highbay chống cháy nổ".

### Bảng Giữ/Bỏ ý của bài 3821 (đọc toàn bài qua REST API ngày 09/12/2026, khoảng 1.400 từ)

| Nhóm | Ý trong bài 3821 | Lý do |
|---|---|---|
| **Giữ** | Khung 5 mức 50W, 100W, 150W, 200W, 250W; mỗi mức 4 mục: thông số, model, giá, ưu nhược | Chỉ đạo người dùng: giữ tuyến nội dung |
| **Giữ** | Công trình phù hợp theo mức (kho hóa chất, trạm xăng dầu, nhà máy sơn, lọc dầu) và chiều cao lắp gợi ý | Đúng kinh nghiệm chung; viết lại thành cột "cao lắp tham khảo" kèm điều kiện, không khẳng định cứng |
| **Giữ** | Model HALEDCO HLEP1, HLEP2 (50-200W) | Còn trang hãng; mở lại từng trang, lấy thông số theo trang |
| **Giữ** | Quang thông theo công suất (6.500, 13.000, 19.500, 26.000 lm) | Khớp trang HLEP1, HLEP2 (đã mở 09/12/2026); chỉ nêu theo từng model |
| **Bỏ vì sai hoặc lỗi thời** | Bảng "130 lm/W, 65.000 giờ, Ra 85, IECEx" áp cho cả 5 mức | Trang hãng ghi Ra trên 70, tuổi thọ 50.000-65.000 giờ; HLEP1, HLEP2 không ghi IECEx, chỉ ghi "Exd II" ở một số trang |
| **Bỏ vì sai hoặc lỗi thời** | HLEP2-250W, HLEP1-250W, HLEP4-100/150/200W | Trang hãng không có (404 ngày 09/12/2026); HLEP4-50W cũng 404 hôm nay |
| **Bỏ vì sai hoặc lỗi thời** | IP65 và Ra 80 cho 250W; "-100 độ C đến +50 độ"; "-40 độ C đến +50 độ"; "kính cường lực 7 mm" | Không có nguồn từng model; -100 độ C vô lý |
| **Bỏ vì sai hoặc lỗi thời** | Toàn bộ giá cũ 1.550.000-8.050.000 đồng | Không nguồn, không ngày, mâu thuẫn bài 4098 |
| **Bỏ vì sai hoặc lỗi thời** | "Tiết kiệm điện 70% so với đèn LED thông thường", "tuổi thọ cao vì đạt chuẩn chống nổ", "tiết kiệm điện năng vượt trội", "RoHS, CE, IECEx" cho 150W | Không mốc so sánh, nhầm quan hệ nguyên nhân, chứng nhận không nguồn |
| **Bỏ vì sai hoặc lỗi thời** | "tối ưu", "tốt nhất", "bán chạy", "Quý khách", câu quảng cáo "chính sách giá tốt", "chiết khấu ưu đãi tốt nhất" | Từ cấm, câu quảng cáo chưa kiểm chứng |
| **Bỏ vì sai hoặc lỗi thời** | Nhược điểm "giá cao hơn nhiều lần đèn huỳnh quang chống nổ" lặp ở cả 5 mức | Lặp, chưa nguồn; thay bằng nhược điểm riêng từng model |
| **Bỏ vì ngoài phạm vi** | Link "đèn LED highbay 100w bán chạy giá rẻ" (đèn thường), nhắc "đèn báo pha chống nổ" cuối mục 200W | Ngoài phạm vi highbay chống nổ |

## 5. Kiểm tra phạm vi

Đèn highbay chống nổ cho nhà xưởng, kho hóa chất, kho nhiên liệu: trong phạm vi (Knowledge mục 4, "đèn chống cháy nổ" là chủ đề phụ đã có bài). HLB không bán đèn chống nổ, nên bài lấy sản phẩm và giá từ nguồn bên ngoài, không gắn chính sách bảo hành HLB cho các model này.

## Dữ liệu model: tình trạng xác minh (mở ngày 09/12/2026)

| Mức | Model đã mở được | Thông số lấy được | Còn thiếu |
|---|---|---|---|
| 50W | HALEDCO HLEP1-50W, HLEP2-50W (trang hãng); Potech OHBF8231-50 | HLEP: 6.500 lm, IP66, PF trên 0,95, 120 độ, hợp kim nhôm; Potech: Ex d IIC T6, Zone 1-2, IP66, 6.000 lm, Ra từ 80, Ø347 x 266 mm | Nhóm khí, cấp T trên trang HALEDCO |
| 100W | HLEP1-100W, HLEP2-100W; Potech OHBF8267-100 (12.000 lm); Benwei 100W (13.000 lm, IP66, IK10) | Trang HLEP2-100 ghi đạt chuẩn chống nổ Exd II | Ex đầy đủ Potech 100W cần mở lại |
| 150W | HLEP1-150W (chứng nhận Exd II), HLEP2-150W; Potech OHBF8267-150 (Ex demb IIC T6 Gb, Zone 1-2, IP66, 18.000 lm); Benwei 150W (19.500 lm, ATEX không kèm số); Athaco ATCN150W (Exd II BT4, IP54, 24 tháng) | Đủ cho 5 model | Quang thông Athaco chỉ suy từ lm/W |
| 200W | HLEP1-200W, HLEP2-200W; Potech OHBF8119-200 (Ex d e mb IIC T6 Gb, Zone 1-2, IP66, 24.000 lm, 90 độ); PolyLed NP-HBCN200 (Exd II BT6 Gb, IP65, 22.000 lm, giá niêm yết 4.500.000 đồng) | Đủ | Bảo hành Potech, PolyLed không ghi số |
| 250W | Không có model HALEDCO hoặc Potech. Soho SH-HB5-250SMD (IP65, 24 tháng, giá liên hệ), Crown Extra GYD620 (cả dòng 50-250W, Ex d e mb IIC T6, IP66) theo bài 4098 | Rất ít | Quang thông, Ex của Soho |

## Câu hỏi cho người dùng

Gom ở outline mục 6.

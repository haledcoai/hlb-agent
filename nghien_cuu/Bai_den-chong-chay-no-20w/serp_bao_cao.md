**Bước 1: Nghiên cứu SERP** (Google Việt Nam, SerpApi, 01/12/2026 04:03)

**Lưu ý trước khi duyệt:** (1) Top 8 kết quả không có bài blog nào, đều là trang sản phẩm hoặc danh mục của cửa hàng. (2) Website đã có bài đúng từ khóa này: ID 4069, `/tu-van/den-chong-chay-no-20w/`, tiêu đề "TOP 9 đèn chống cháy nổ 20w bán chạy nhất - Báo giá 2023", cập nhật lần cuối 08/12/2023, đang công khai. Viết bài mới cùng slug và từ khóa sẽ tranh nhau với 4069, nên đề xuất ở mục 4 là viết lại 4069 (đăng bằng `--update 4069`), không tạo bài mới.

1. **Search intent:** chủ yếu là tìm mua và xem thông số, giá một bộ đèn chống cháy nổ 20W cụ thể (đèn thẳng 1,2 m, đèn tròn treo trần, bóng bulb E27). Một phần nhỏ muốn biết 20W sáng cỡ nào và dùng được ở đâu ("Đèn 20W sáng như thế nào?", "Đèn chống cháy nổ là gì?" trong mục Mọi người cũng hỏi). Ý "tìm hiểu cách chọn" có nhưng yếu hơn ý "mua".

2. **Định dạng nội dung:** 8/8 kết quả là trang sản phẩm hoặc thẻ sản phẩm, 0 bài blog. Ví dụ: Rạng Đông (bộ đèn chống nổ 20W, CN01 1200/20W.PLUS, 3 trang gồm cửa hàng của hãng), haledco.com (HLEP1-20w), Hasoco, Paragon BCD 200 (anlacphat.com), Zalaa (bulb E27 20W-80W), Thiên Lộc (máng treo trần 20W). Định dạng hợp nhất là trang danh mục hoặc sản phẩm. `python tools/danh_muc.py tim "đèn chống cháy nổ 20w"` và `"chống cháy nổ"` đều báo KHÔNG KHỚP (01/12): website chưa có danh mục đèn chống cháy nổ, và CSV sản phẩm (`loc_san_pham.py`) chưa có dòng nào đèn chống cháy nổ 20W. Vì vậy bài blog khó lên top cho đúng cụm này; giá trị còn lại là bắt truy vấn tìm hiểu (chọn dạng nào, dùng ở đâu, đọc nhãn Ex).

3. **Gộp hay tách:** chỉ có từ khóa chính, không có cụm khác để gộp. Từ khóa phụ tự đề xuất ở outline mục 3 (nguồn: mục Tìm kiếm liên quan và Mọi người cũng hỏi của SERP).

4. **Kiểm tra trùng chủ đề trên website** (ô tìm kiếm website, REST API, Knowledge mục 2.4): **TRÙNG BÀI CŨ ID 4069** (xem lưu ý). Nội dung 4069 (khoảng 1.700 từ): toplist 9 loại đèn 20W (Haledco, đèn 1,2 m, Philips, Rạng Đông, chip mắt, Duhal, tuýp LED, bulb), mỗi loại có thông số và giá. Vấn đề của bài cũ: số liệu và giá 2023 đã cũ; có câu "Tiết kiệm 70% điện năng" (Knowledge mục 5 cấm); dùng "tốt nhất", "bán chạy nhất", "chất lượng nhất" (từ tuyệt đối); thông số nhiều mẫu không nêu nguồn; địa chỉ, hotline cũ ở cuối bài. Các bài khác cùng chủ đề đã có: 4077 (40W), 4082 (50W), 3874 (100W), 3935 (80W), 7308 (đèn tuýp), 3904 (1m2), 3922 (máng), 3509 (là gì), 3897 (giá rẻ), 3979 (bảng báo giá), 6121 (tiêu chuẩn). Bài 40W và 50W đang được lập outline riêng.
   - **Hướng đã chốt (người dùng, 12/2026):** viết lại 4069 bằng `--update 4069`, giữ viết blog (không làm danh mục), theo góp ý chuyển thành bài TOPLIST các sản phẩm đang TOP Google (xem bảng bên dưới). Phương án cũ để tham khảo: (a) viết lại 4069 theo `--update 4069` (giữ URL, bỏ toplist giá 2023, chuyển sang bài hướng dẫn chọn); hoặc (b) giữ 4069 nguyên và chuyển từ khóa thành trang danh mục khi website có sản phẩm. Không nên viết bài mới slug khác nhắm cùng từ khóa vì sẽ tự cạnh tranh với 4069.
   - Bảng giá và thông số hãng cũ trong 4069: không chuyển sang bài mới nếu chưa xác minh trên website chính thức của hãng.

5. **Kiểm tra phạm vi:** thuộc chủ đề phụ "đèn chống cháy nổ" (Knowledge mục 4), viết được khi gắn với nhà xưởng, nhà máy, kho hóa chất, trạm xăng dầu. Công suất 20W là nhỏ, dùng chiếu sáng điểm hoặc phòng nhỏ, nên góc bài phải nói rõ giới hạn 20W và khi nào cần lên 40W, 50W (tránh trùng nội dung bài 40W, 50W: bài này nói về "20W đủ cho khu nào, dạng nào", không lặp mục chọn theo vùng nguy hiểm chi tiết).

**Khác biệt so với bài 40W, 50W:** 40W tập trung đèn thẳng và tròn cho phòng nhỏ - trung bình; 50W tập trung highbay, đèn pha. Bài 20W tập trung dạng nhỏ nhất (đèn thẳng 1 x 20W, đèn tròn nhỏ treo tường hoặc trần thấp, bulb E27 20W), chiếu sáng điểm, tủ điện, cửa kho, hành lang, và bài toán "thay bóng huỳnh quang chống nổ 18W, 36W".

**Ý trong bài cũ 4069 (nhóm Giữ, Bỏ):**

| Nhóm | Ý |
|---|---|
| Giữ | Phân loại 20W theo dạng đèn (đèn thẳng 1,2 m, tuýp, bulb E27, đèn tròn); đọc thông số quang thông, IP, ký hiệu chống nổ trên nhãn; đèn công suất nhỏ hợp không gian nhỏ, độ sáng thấp |
| Bỏ vì sai hoặc lỗi thời | Giá 2023 của từng hãng; "Tiết kiệm 70% điện năng"; "tốt nhất", "bán chạy nhất"; thông số Haledco, Philips, Rạng Đông, Duhal không nêu nguồn; địa chỉ, hotline cũ ở mục 10 |
| Bỏ vì ngoài phạm vi bài | Toplist 9 loại kèm giá (nay làm lại toplist 6 model đang TOP, không kèm giá cũ); mục "Địa chỉ bán đèn giá rẻ" (bài dạng mua hàng, khác intent hướng dẫn chọn) |

**Văn bản bài top:** top 8 không có bài blog (quy tắc chỉ lưu bài blog). Đã lưu 2 trang đọc được (rangdong.com.vn trả 0 từ, haledco.com 1.270 từ) và danh sách kết quả ở `nghien_cuu/Bai_den-chong-chay-no-20w/serp/`. 6 trang còn lại bị chặn mạng (403), không lưu vì đều là trang sản phẩm.

**Danh sách sản phẩm đang TOP (bổ sung theo góp ý người dùng, 01/12/2026; nguồn SerpApi và `serp/_ket_qua_den-chong-chay-no-20w.json`, không gọi lại SerpApi):**

| Vị trí SERP | Hãng, model | Dạng | Thông số có nguồn từ trang | HLB có bán (CSV) |
|---|---|---|---|---|
| 1, 3, 7 | Rạng Đông, bộ đèn LED chống nổ CN01 1200/20W.PLUS | Đèn thẳng 1,2 m | 20W, 220V/50Hz, IP54; 6500K (3000K/6500K ở trang 7); quang thông 2000 lm (trang 1, 3) hoặc 2400/2600 lm (trang 7): 3 trang lệch nhau; 30.000 giờ, 1320 mm (trang 3) | Không có dòng trong CSV |
| 2 | HALEDCO, HLEP1-20w | Đèn tròn, thân hợp kim nhôm | 20W, 165-265 VAC, PF >0.95, 2600 lm, IP66, Ra >70, D190 x H110 mm, góc 120 độ, bảo hành 2 năm; Ex cụ thể chưa nêu (chỉ ghi ISO, IEC) | Không có dòng trong CSV |
| 4 | Hasoco, đèn LED chống cháy nổ nhà xưởng 20W | Chưa rõ | Chỉ có mô tả SERP (dùng ở trạm xăng dầu, nhà máy hóa chất, hầm mỏ, bồn chứa dầu); [CẦN BỔ SUNG] | Không |
| 5 | Paragon BCD 200 20W (đèn phòng nổ dùng bóng bulb) | Bulb trong chụp phòng nổ | Chỉ có mô tả SERP (vòng đệm mối nối, ốc thép không gỉ); [CẦN BỔ SUNG] | Không |
| 6 | Zalaa, bulb LED E27 20W-50W | Bulb E27 | Chỉ có mô tả SERP (dải 20W đến 80W, kết cấu thép - kính - hợp kim); [CẦN BỔ SUNG] | Không |
| 8 | Thiên Lộc, máng đèn LED chống nổ treo trần 20W | Máng tròn treo trần | Hợp kim nhôm sơn tĩnh điện, màu xám, φ145 x H350 mm (SERP); IP, quang thông, Ex [CẦN BỔ SUNG]; giá trong snippet không dùng | Không |

`python tools/loc_san_pham.py "chống cháy nổ 20w"` (01/12/2026): 0/113 dòng. Cả 6 model chỉ lấy từ SERP. Hasoco, Paragon, Zalaa, Thiên Lộc không mở được trang (tên miền ngoài danh sách mạng phiên cloud), nên thông số các mục này còn thiếu; đã nêu ở outline mục 6.

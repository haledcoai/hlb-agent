Nghiên cứu 08/12/2026. Viết lại bài ID 1499 (cũ: "Bảng giá đèn Led nhà xưởng 80W đầy đủ thương hiệu") sang chủ đề mới theo quyết định của người dùng.

## 0. Từ khóa chính đề xuất

**đèn led nhà xưởng 80w chiếu sáng bao nhiêu m2** (slug đề xuất: `den-led-nha-xuong-80w-chieu-sang-bao-nhieu-m2`).

Đã chạy SerpApi 5 cụm (kết quả lưu ở `serp/_ket_qua_*.json`):

| Cụm | Kết quả top | Kết luận |
|---|---|---|
| đèn led nhà xưởng 80w chiếu sáng bao nhiêu m2 | 5/9 bài hướng dẫn hoặc tính toán (lightingviet, vinaled, duykhoa, daxin, kosoom), 4/9 trang sản phẩm (B4-80 của HLB ở vị trí 1, Thành Đạt, Bến Thành, TLC) | CHỌN. Intent tìm hiểu, gần nhất với chủ đề người dùng chốt |
| đèn highbay 80w lắp độ cao bao nhiêu | duykhoa, hoangquocbao, vinaled (bài), lightingviet (danh mục), 2 bài Facebook | Cùng intent, trùng duykhoa/vinaled với cụm 1: GỘP làm từ khóa phụ |
| đèn led nhà xưởng 80w dùng cho xưởng nào | thietbibenthanh, denled.com, tlclighting, TKD, mpe, hoangphat: đa số trang sản phẩm | Lệch sang sản phẩm: không làm chính, giữ làm ý trong bài |
| đèn 80w chiếu sáng được bao nhiêu mét vuông | đèn đường, Shopee, Facebook, đèn âm trần | Lệch intent (đèn đường, dân dụng): BỎ |
| đèn led 80w lắp nhà xưởng cao 5m | 5/8 trang sản phẩm, Facebook, shopee | Lệch sang sản phẩm: BỎ |

Từ khóa trần "đèn led nhà xưởng 80w" là từ khóa danh mục `/den-led-nha-xuong-80w/` (có 6 sản phẩm), không dùng làm từ khóa chính.

Từ khóa phụ gợi ý (giữ trong bài, tối đa 5): `đèn highbay 80w lắp độ cao bao nhiêu`, `đèn led nhà xưởng 80w dùng cho xưởng nào`, `cách tính số lượng đèn led nhà xưởng 80w`, `khoảng cách lắp đèn nhà xưởng 80w`, `đèn 80w xưởng 200-500m2`.

## 1. Search intent

Người tìm đang cân nhắc mua hoặc thay đèn 80W và muốn biết một bộ đèn phủ được bao nhiêu m2, trần cao bao nhiêu thì dùng được, xưởng của mình cần mấy bộ. Intent tìm hiểu và tính toán, nằm ở giai đoạn trước khi hỏi giá. Không phải intent tra giá (cụm giá thuộc danh mục 80W).

## 2. Định dạng nội dung

Bài blog hướng dẫn tính (kiến thức kèm ví dụ tính số đèn). Bằng chứng: top 8 gồm 5 bài hướng dẫn (lightingviet, vinaled, duykhoa, daxin, kosoom) và 3 trang sản phẩm (B4-80 của HLB, Thành Đạt, Bến Thành). Khoảng trống: không bài nào tính riêng cho 80W; các ví dụ tính đều dùng đèn 100W-150W (lightingviet 1.000 m2 với 150W, vinaled 500 m2 với 150W, daxin 100W). Có chỗ cho bài nhắm riêng 80W. Văn bản các bài blog đã lưu ở `serp/` (02, 03, 06, 07, 08; đã bỏ trang sản phẩm).

Lưu ý: trang sản phẩm B4-80 của HLB đang xếp hạng 1 cho cụm này nhờ tiêu đề "chiếu sáng nhà xưởng rộng 500m2". Bài blog mới không thay trang này mà dẫn người đọc sang B4-80 và danh mục 80W (đúng ý bài link về danh mục để bán). Không cần chuyển sang danh mục (`danh_muc.py tim` có danh mục 80W nhưng SERP của cụm này nghiêng về bài hướng dẫn).

## 3. Gộp hay tách

- Gộp vào bài: "đèn highbay 80w lắp độ cao bao nhiêu" (top trùng duykhoa, vinaled, hoangquocbao với cụm chính).
- Giữ như ý trong bài: "dùng cho xưởng nào" (phần "chọn khi nào, không chọn khi nào").
- Tách (chủ đề riêng, chưa làm): "giá đèn led nhà xưởng 80w" thuộc danh mục 80W, không viết blog; "đèn led công nghiệp 80w chống nổ" đã có bài 3935.

## 4. Kiểm tra trùng chủ đề trên website

- **Danh mục `/den-led-nha-xuong-80w/`** (6 sản phẩm B1, B2, B3, B4, B5, B11 - 80): chủ đề giá và mua. Bài mới không nhắm cụm giá, link về danh mục làm đích bán.
- **8514 "Cách chọn đèn LED nhà xưởng: 6 bước theo chiều cao và môi trường"** (đã xuất bản): dạy quy trình chọn chung cho mọi công suất, có bảng công suất theo chiều cao, MF theo môi trường và ví dụ 1.200 m2 cao 9 m dùng BUFO4-150. Ranh giới để không lặp: bài mới chỉ nói về 80W (10.400 lm), không dạy lại 6 bước, bảng chiều cao chung, độ rọi theo loại xưởng, IP theo môi trường. Ví dụ tính của bài mới dùng diện tích nhỏ và vừa (200-500 m2, trần 5-8 m), đèn 80W; không lặp ví dụ 1.200 m2. Chỉ dẫn ngắn về 8514 ở chỗ cần quy trình chọn tổng quát. Công thức N = E x S / (Φ x UF x MF) và bảng MF đã có ở 8514: bài mới dùng lại công thức nhưng không giải thích lại dài.
- **5793 "TOP 7 đèn LED công nghiệp 80w bán chạy rẻ nhất 2023"**: toplist sản phẩm B1-B5, B11 và chống nổ (tiêu đề cũ, có "rẻ nhất"). Khác intent (liệt kê model, giá). Không lặp ý; bài mới không liệt kê lại thông số từng model, chỉ so điểm khác biệt về chiều cao lắp (B11-80 khác B1-B5).
- **3935** chống nổ 80w: khác chủ đề.
- Không có bài nào khác nhắm "80W chiếu sáng bao nhiêu m2".

## 5. Kiểm tra phạm vi

Thuộc chiếu sáng nhà xưởng, trong phạm vi. Lưu ý nội dung SERP đèn đường, đèn dân dụng không dùng làm nguồn.

## Dữ liệu trang sản phẩm 80W (đã mở 08/12/2026, đủ 6 trang)

Chung cả 6 model: 80W, 10.400 lm, 130 lm/W, PF 0,98, Ra 85, IP40, góc mở 90/120 độ, 2700-3500K và 5500-6700K, bảo hành 24 tháng, CSV khớp với trang. Không ghi chống nước.

| Model | Cao lắp (trang ghi) | Khoảng cách giữa đèn | Tuổi thọ | Diện tích trang ghi | Kích thước, cân nặng |
|---|---|---|---|---|---|
| B1-80 | 7-8 m | 6-8 m | 65.000 giờ | "xưởng diện tích nhỏ" | Ø420 x H630 mm, 3 kg |
| B2-80 | 7-8 m | 6-8 m | 65.000 giờ | 200-500 m2 | Ø420 x H630 mm, 3 kg |
| B3-80 | 7-8 m | 6-8 m | 65.000 giờ | "quy mô nhỏ" | Ø420 x H560 mm, 3 kg |
| B4-80 | 7-8 m | 6-8 m | 65.000 giờ | 200-500 m2 | Ø420 x H460 mm, 1,8 kg |
| B5-80 | 7-8 m | 6-8 m | 50.000 giờ | "không gian hẹp, ánh sáng trung bình" | không ghi, 2,8 kg |
| B11-80 | 5-6 m | 6-8 m | 50.000 giờ | không ghi | Ø420 x H380 mm, 3,3 kg |

B1, B11 dùng chip COB (một chip); B2, B3, B4, B5 dùng 80 chip SMD.

Phép thử độ nhất quán (Python): 80W cho 10.400 lm; với UF 0,8 và MF 0,7 (xưởng bụi trung bình), một bộ phủ được khoảng 58 m2 ở 100 lux, 39 m2 ở 150 lux, 29 m2 ở 200 lux, 19 m2 ở 300 lux. Lưới 7 x 7 m (49 m2) chỉ đạt khoảng 119 lux, lưới 6 x 6 m đạt khoảng 162 lux, lưới 8 x 8 m đạt khoảng 91 lux. Tức "treo 7-8 m, cách nhau 6-8 m" trên trang chỉ ra độ rọi khoảng 90-160 lux, đủ cho kho, lắp ráp thô, không đủ cho xưởng cần 300 lux. Đây là điểm bài mới nói rõ (giả định ghi đầy đủ, không phải dữ liệu trang). Ngoài ra "200-500 m2" trên trang là diện tích cả xưởng dùng nhiều bộ, không phải một bộ.

## Bảng ý bài gốc 1499 (theo chủ đề mới)

Bài gốc đọc qua API hôm nay (3 phần: bảng giá theo hãng, bảng giá HLB, chất lượng HLB, yếu tố giá, mua ở đâu). Các sai lệch đối chiếu với trang sản phẩm và quy tắc.

**Nhóm 1: GIỮ (đưa vào outline, viết lại)**

| Ý bài gốc | Cách dùng |
|---|---|
| Ứng dụng: xưởng quy mô vừa và nhỏ | Giữ ý, thay bằng số: diện tích tính từ lm và độ rọi |
| Cao lắp và khoảng cách đèn | Giữ chủ đề nhưng sửa số (xem nhóm 2) |
| Quang thông, hiệu suất, Ra, nhiệt độ màu của 80W | Giữ phần cần để tính (10.400 lm, 130 lm/W, Ra 85); nhiệt độ màu chỉ nhắc ngắn |
| Tuổi thọ, IP40 chống bụi, không chống nước | Giữ ngắn trong phần "khi nào không dùng 80W" (IP40: không dùng ngoài trời, nơi ẩm) |

**Nhóm 2: BỎ vì sai hoặc lỗi thời (ghi vào phần C của bài mới)**

| Ý bài gốc | Lỗi |
|---|---|
| Trần 4-6 m, khoảng cách đèn 5-6 m | Lệch trang sản phẩm: 5-6 m chỉ đúng B11-80, B1-B5 ghi 7-8 m và 6-8 m |
| Tuổi thọ "65000 giờ" chung | Chỉ B1-B4; B5 và B11 là 50.000 giờ |
| Bảng giá loại 1, 2, 3 (800.000-3.050.000 đ) và chip Nichia/Cree/Bridgelux + nguồn Meanwell theo hạng | Lệch giá CSV hiện nay (1.068.121-1.665.000 đ cho 6 model); trang sản phẩm ghi khách có thể yêu cầu chip, nguồn, không có 3 hạng |
| "Chip và nguồn nhập khẩu chính hãng cam kết", "không chứa thủy ngân, chì", "chống hút bụi cao" | Không có nguồn xác nhận trên trang |
| "Tiết kiệm điện khoảng 70%" không kèm mốc so sánh | Thiếu mốc (quy tắc 08/12/2026) |
| "ISO theo TCVN 7722-1:2009 / IEC 60598-1:2008", "ISO 9001:2015", "chứng nhận CE, RoHS" | Trang ghi ISO, CE, RoHS không kèm số; ISO là chứng nhận hệ thống quản lý, không phải sản phẩm. Không nhắc mã |
| "Nhà máy sản xuất của Denlednhaxuongcaocap.com", "công nghệ hiện đại, dây chuyền tiên tiến" | HLB phân phối, không sản xuất (cấm) |
| Chiết khấu 15-45%, Haledco "chiết khấu 45%" | Không có nguồn nội bộ; nhắc haledco cấm |
| "dòng cao cấp", "loại 1 cao cấp", "chất lượng tốt", "tuyệt vời" | Câu quảng cáo chưa kiểm chứng |

**Nhóm 3: BỎ vì ngoài phạm vi bài mới (phần lớn bài gốc)**

- Bảng giá theo hãng (Rạng Đông, HALEDCO, Duhal, Philips OEM, MPE) và dải giá: thuộc danh mục 80W.
- Bảng giá HLB theo hạng, "Yếu tố quyết định sự khác nhau về giá" (chip, nguồn, tản nhiệt, chiết khấu, khuyến mại, bảo hành).
- "Mua đèn 80W ở đâu" (sàn TMĐT, thương hiệu, nhà phân phối), có link và nhắc cửa hàng khác (Thiết bị Bến Thành, An Lạc Phát, HALED STORE).
- Danh sách link giá 50W, 150W, 200W, 250W.

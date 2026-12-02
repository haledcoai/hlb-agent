**Bước 1: Nghiên cứu SERP** (Google Việt Nam, SerpApi, 02/12/2026 16:26)

**Lưu ý trước khi duyệt:** (1) Top 8 không có bài blog nào, đều là trang sản phẩm hoặc danh mục cửa hàng. (2) Chỉ 2 trong 8 kết quả thật sự là đèn 0,6 m (MPE LE-60T/V 20W ở vị trí 1 và 4, LEDMART LM-MCN-600 ở vị trí 2); các kết quả còn lại là đèn 1,2 m (Shine Light SLCN06, Lizuvi BPY-2x36W), đèn 60W (Hasoco, congtydenled) hoặc đèn tuýp 18W/36W (Shopee), tức Google đang trộn "0.6m" với "60w". (3) Website đã có bài đúng từ khóa này: ID 4147, đang công khai, viết lại bằng `--update 4147`.

## 1. Search intent

Chủ yếu là tìm mua một bộ đèn chống cháy nổ dài 0,6 m (6 tấc) để thay hoặc lắp mới ở khu nhỏ có khí, hơi dễ cháy, xem thông số và giá. Có một phần nhỏ muốn biết bộ 0,6 m dùng ở đâu và đọc nhãn chống nổ thế nào. Ý "tìm hiểu cách chọn" yếu hơn ý "mua".

## 2. Định dạng nội dung

8/8 kết quả là trang sản phẩm hoặc thẻ sản phẩm của cửa hàng (Hoàng Phát Lighting, LEDMART, Điện Nước Quốc Dũng, Shine Light, Lizuvi, Shopee, Hasoco, congtydenled), 0 bài blog. Định dạng hợp nhất là trang danh mục hoặc sản phẩm. `python tools/danh_muc.py tim "chống cháy nổ"` và `"chống nổ"` đều báo KHÔNG KHỚP (02/12/2026), CSV sản phẩm HLB cũng 0 dòng đèn chống nổ, nên chưa có trang nào để chuyển sang. Người dùng đã chốt viết lại bài blog 4147; bài blog khó lên top cho đúng cụm này, giá trị còn lại là bắt truy vấn tìm hiểu (chọn đơn hay đôi, đọc nhãn Ex, IP) và phân biệt "0.6m" với "60W".

## 3. Gộp hay tách

Chỉ có từ khóa chính, từ khóa phụ tự đề xuất (xem outline mục 3). Cụm "đèn chống cháy nổ 60w" cho kết quả top khác hẳn (Hasoco, congtydenled là đèn pha, đèn nhà xưởng 60W), nên tách, không gộp. Các cụm 1,2 m cũng tách (Shine Light, Lizuvi).

## 4. Kiểm tra trùng chủ đề trên website

**TRÙNG BÀI CŨ ID 4147**, `/tu-van/den-chong-chay-no-0-6m/`, tiêu đề "TOP 8 đèn chống cháy nổ 0.6m giá rẻ - bán chạy nhất 2023" (đọc qua REST API 02/12/2026). Đề xuất: viết lại 4147 bằng `--update 4147` (giữ URL), không tạo bài mới. Website chưa có bài, danh mục hay sản phẩm chống cháy nổ nào khác cùng cụm 0,6 m. Bài cùng nhóm đã có: 3509 (là gì), 3897 (giá rẻ), 3979 (bảng báo giá), 3904 (1m2), 3922 (máng), 7308 (đèn tuýp), 4069 (20W, đang viết lại), 4077 (40W), 4082 (50W).

## 5. Kiểm tra phạm vi

Thuộc phạm vi (chiếu sáng nhà xưởng, kho, khu có khí hơi cháy), nhưng nên giữ trong khu công nghiệp: hành lang, phòng ắc quy, kho hóa chất, trạm bơm. Bỏ các ý nhà phố, căn hộ, văn phòng (trang Quốc Dũng ghi như vậy) vì lệch phạm vi và sai ngữ cảnh đèn chống nổ.

## Bảng ý bài gốc 4147 (đọc nguyên văn, 02/12/2026)

| Nhóm | Ý |
|---|---|
| Giữ | Chia theo dạng đèn (đơn, đôi 2x20W, 20W) làm gợi ý các cỡ công suất hay gặp ở bộ 0,6 m; ý "chống nổ dùng cho kho xăng dầu, trạm đổ xăng, khí gas, hầm mỏ"; ý IP54 chỉ dùng trong nhà, không hợp nơi ẩm cao; ý đèn Ex d có ống thủy tinh bảo vệ, thân hợp kim nhôm, lưới thép chống va đập; ý nhóm khí IIA, IIB, Zone 1, Zone 2 (kiểm lại bằng nguồn tiêu chuẩn trước khi dùng); ý cảnh báo hàng nhái thương hiệu |
| Bỏ vì sai hoặc lỗi thời | Tiêu đề "TOP 8", "giá rẻ", "bán chạy nhất 2023"; chuỗi "EZ2-4012GT-060-X21" gọi là tiêu chuẩn chống nổ (đây là mã, không phải tiêu chuẩn); "tiết kiệm điện năng tới 70%" (Knowledge mục 5); toàn bộ giá 2023 (1.000.000-1.200.000, 915.000-1.500.000, 4.500.000, 6.519.000-9.412.000...); Philips "tiêu chuẩn chống cháy nổ: IP54" (IP không phải tiêu chuẩn chống nổ); Điện Quang Exd II BT6 (không kiểm chứng được trên dienquang.com); chip Osram, Cree, Nichia, Bridgelux, tuổi thọ 50.000 giờ không nguồn; "chất lượng hàng đầu", "ưa chuộng hàng đầu", "phù hợp nhất"; ưu, nhược điểm không nguồn của từng hãng |
| Bỏ vì ngoài phạm vi bài | Mục 9 "Địa chỉ bán", địa chỉ văn phòng và hotline cũ; link nội bộ về đèn nhà xưởng 150w, 1m2, cao áp, huỳnh quang chống cháy nổ (chuyển về mục link của outline); đèn tuýp LED 8W 193.000-435.000 đồng (đèn tuýp thường, không chống nổ) |

## Danh sách sản phẩm 0,6 m thấy trên SERP (nguồn `serp/_ket_qua_den-chong-chay-no-0-6m.json`)

| Vị trí | Hãng, model | Thông số có nguồn | HLB có bán |
|---|---|---|---|
| 1, 4 | MPE LE-60T/V (bộ đèn 0,6 m) | 20W, 1.850 lm, 600 x 90 x Ø75 mm, chip SMD 2835 (trang Quốc Dũng); Hoàng Phát bán dòng MPE nhưng trang mở được chỉ ghi chi tiết cho LE-120 1,2 m | Không (CSV 0 dòng) |
| 2 | LEDMART LM-MCN-600 (máng đơn 0,6 m) | 9W, dài 600 mm, bảo hành 2 năm, giá "liên hệ"; IP, Ex, vật liệu: trang không ghi | Không |

**Văn bản bài top:** top 8 không có bài blog; đã lưu 5 trang đọc được hoặc ít chữ vào `nghien_cuu/Bai_den-chong-chay-no-0-6m/serp/` (ledmart.vn và congtydenled.com.vn gần như rỗng; thông số LEDMART lấy bằng WebFetch).

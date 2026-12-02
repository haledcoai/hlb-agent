**Bước 1: Nghiên cứu SERP** (làm lại lần 2, 02/12/2026, theo góp ý người dùng: tổng hợp mẫu đang TOP Google và kiểm nhà sản xuất; Google Việt Nam qua SerpApi, 8 truy vấn, 11 lượt trang)

**Lưu ý trước khi duyệt:** (1) Các truy vấn quét: "đèn chống cháy nổ 0.6m" (trang 1, 2, 3), "đèn chống nổ 0.6m" (trang 1, 2), "đèn chống cháy nổ 6 tấc" (trang 1, 2), "máng đèn chống nổ 0.6m đôi", "đèn tuýp chống nổ 60cm", "đèn tuýp LED chống cháy nổ 0.6m", "máng đèn chống cháy nổ 0.6m nhà sản xuất", "đèn chống cháy nổ 60cm ATEX IECEx". Google Shopping cho "đèn chống cháy nổ 0.6m" trả 40 kết quả toàn là trà, ấm pha trà, không có đèn nào. (2) Gần như toàn bộ kết quả 0,6 m là trang cửa hàng (đại lý) bán lại, 0 bài blog; trên mỗi trang đại lý, mục nhà sản xuất thường để trống hoặc ghi "xuất xứ Trung Quốc". (3) Chỉ 3 mẫu 0,6 m qua được hai điều kiện: trang của chính hãng (có pháp nhân, website riêng) mở được và có thông số chiều dài 0,6 m. các nhóm còn lại bị loại, lý do ở bảng dưới. Số mẫu thấp hơn mức ưu tiên 5-7 vì không có nguồn kiểm chứng cho các mẫu còn lại; không thêm cho đủ số. (4) Website đã có bài đúng từ khóa này: ID 4147, đang công khai, viết lại bằng `--update 4147`.

## 1. Search intent

Chủ yếu là tìm mua bộ đèn, máng hoặc tuýp chống cháy nổ dài 0,6 m (6 tấc) cho khu nhỏ có khí, hơi dễ cháy; xem thông số, hãng, giá. Có thêm ý đọc ký hiệu Ex, IP và phân biệt loại đơn, đôi. Ý "mua" mạnh hơn ý "tìm hiểu".

## 2. Định dạng nội dung

Trên hơn 60 kết quả organic của 11 lượt truy vấn: 0 bài blog; trang sản phẩm hoặc danh mục cửa hàng chiếm toàn bộ (dailydenled, elmall, Lizuvi, Sunky, Hasoco, Athaco, Lotus, Ledmart, Thành Đạt, Ban Mai, Hoàng Phát...), cộng vài thẻ Shopee. Định dạng hợp nhất của SERP là trang sản phẩm hoặc danh mục. `python tools/danh_muc.py tim "chống cháy nổ"` và `"chống nổ"` đều KHÔNG KHỚP (02/12/2026) và CSV sản phẩm HLB 0 dòng đèn chống nổ, nên chưa có trang danh mục để chuyển sang. Người dùng đã chốt viết lại bài blog 4147 và đổi sang dạng tổng hợp mẫu đang lên Google (góp ý 02/12/2026), theo khuôn bài 50W (ID 4082).

## 3. Gộp hay tách

Từ khóa phụ lần 1 giữ nguyên (cùng SERP): "đèn chống nổ 0.6m", "đèn chống cháy nổ 6 tấc", "đèn tuýp LED chống cháy nổ 0.6m". Cụm "đèn chống cháy nổ 60w" cho kết quả khác hẳn (đèn pha, nhà xưởng 60W) nên tách; các cụm 1,2 m (Shine Light SLCN06, Lizuvi BPY, Hodiled) cũng tách. "máng đèn chống nổ 0.6m đôi" và "đèn tuýp chống nổ 60cm" trộn nhiều đèn chống ẩm, đèn tuýp thường, đèn chùm, nên không thêm làm từ khóa phụ.

## 4. Kiểm tra trùng chủ đề trên website

**TRÙNG BÀI CŨ ID 4147**, `/tu-van/den-chong-chay-no-0-6m/`, tiêu đề "TOP 8 đèn chống cháy nổ 0.6m giá rẻ - bán chạy nhất 2023" (đọc qua REST API 02/12/2026), cũng xuất hiện ở vị trí 5 cho "đèn chống nổ 0.6m". Đề xuất: viết lại 4147 bằng `--update 4147` (giữ URL). Website chưa có danh mục hay sản phẩm chống cháy nổ cùng cụm 0,6 m. Bài cùng nhóm đã có: 3509 (là gì), 3897 (giá rẻ), 3979 (bảng báo giá), 3904 (1m2), 3922 (máng), 7308 (đèn tuýp), 4069 (20W), 4077 (40W), 4082 (50W, đã viết lại dạng toplist).

## 5. Kiểm tra phạm vi

Thuộc phạm vi (chiếu sáng khu công nghiệp có khí, hơi cháy). Giữ khu công nghiệp: hành lang, phòng ắc quy, kho hóa chất, trạm bơm. Bỏ ý nhà phố, căn hộ, văn phòng (trang Quốc Dũng ghi như vậy).

## Bảng ý bài gốc 4147 (đọc nguyên văn, 02/12/2026)

| Nhóm | Ý |
|---|---|
| Giữ | Gợi ý chia loại đơn, đôi, cỡ 9W-20W; chống nổ dùng ở kho xăng dầu, trạm đổ xăng, khí gas, hầm mỏ; IP54 chỉ dùng trong nhà; Ex d có ống thủy tinh, thân hợp kim nhôm, lưới thép; nhóm khí IIA, IIB, Zone 1, Zone 2 (kiểm lại nguồn tiêu chuẩn); cảnh báo hàng nhái |
| Bỏ vì sai hoặc lỗi thời | Tiêu đề "TOP 8", "giá rẻ", "bán chạy nhất 2023"; chuỗi "EZ2-4012GT-060-X21" gọi là tiêu chuẩn; "tiết kiệm điện năng tới 70%"; toàn bộ giá 2023; Philips "tiêu chuẩn chống cháy nổ: IP54"; Điện Quang Exd II BT6; chip Osram, Cree, Nichia, Bridgelux, tuổi thọ 50.000 giờ không nguồn; "hàng đầu", "phù hợp nhất"; ưu, nhược điểm không nguồn của từng hãng. Các hãng bài gốc nêu (Philips, Rạng Đông, Điện Quang, Paragon) không có mẫu 0,6 m chống nổ kiểm chứng được: Paragon xem bảng dưới |
| Bỏ vì ngoài phạm vi bài | Mục "Địa chỉ bán", địa chỉ văn phòng và hotline cũ; link nội bộ về đèn 150w, 1m2, cao áp, huỳnh quang; đèn tuýp LED 8W thường |

## Bảng các mẫu 0,6 m tìm được trên Google và kiểm nhà sản xuất (02/12/2026)

Cột "Vị trí" là vị trí organic Google Việt Nam của trang bán (truy vấn, vị trí). Cột "Đã kiểm" ghi trang đã mở bằng WebFetch.

**Nhóm A: đưa vào bài (3 mẫu).** Điều kiện: trang của chính hãng hoặc trang mô tả rõ hãng, pháp nhân; chiều dài 0,6 m có trên trang; có ít nhất hai trong ba chỉ số (quang thông, IP, ký hiệu Ex).

| # | Mẫu | Vị trí trên Google | Trang bán | Nhà sản xuất (theo trang) | Link trang hãng | Thông số theo trang hãng | Đánh giá nhà sản xuất | Đã kiểm |
|---|---|---|---|---|---|---|---|---|
| 1 | HALEDCO HLEP TL3-9W | "đèn chống nổ 0.6m", vị trí 1 (trang 1) | chính trang hãng | Công ty TNHH Công nghệ và Xúc tiến Thương mại HALEDCO (thương hiệu HALEDCO) | haledco.com/den-led/den-led-chong-chay-no/hlep-tl3-9.html (không đưa link vào bài) | 9W; 624 x 100 mm; 1.170 lm; IP66; Ex ghi "Exd II" ở bảng thông số và "Ex de II CT6 Gb" ở mục tiêu chuẩn (hai chỗ không thống nhất); 85-265 VAC; bảo hành 2 năm; vỏ ghi hợp kim nhôm ở bảng và hợp kim thép ở mô tả (không thống nhất); trang ghi ISO 9001:2015, ISO 14001:2015, TCVN 8781:2015; số chứng nhận Ex: không nêu | Có website, có pháp nhân. Knowledge mục 1: HALEDCO sản xuất đèn LED từ 2011 (người dùng xác nhận 21/10/2026); HLB là đơn vị phân phối nên cần nêu rõ quan hệ này trong bài | Có |
| 2 | Ban Mai BM-CN60 | "đèn chống nổ 0.6m", vị trí 7 (trang 1); "máng đèn chống nổ 0.6m đôi", vị trí 4 | ledbanmai.com | Công ty TNHH Đèn LED Ban Mai, trang tự nhận "nhập khẩu, sản xuất - lắp ráp và phân phối" thiết bị LED nói chung | ledbanmai.com/mang-chong-no-0-6m | 0,6 m; IP65; Ex ghi "Exd II BT"; thân hợp kim nhôm sơn tĩnh điện, kính cường lực; công suất, quang thông, bảo hành: không nêu; chứng nhận: không nêu số | Có pháp nhân, 2 địa chỉ ở Hà Nội và Ninh Bình, nhưng trang tự mâu thuẫn ("gần một thập kỷ" và "5 năm hoạt động"), không công bố chứng nhận, không nói rõ tự sản xuất dòng chống nổ. Đưa vào như mẫu "hãng công bố một phần", không gắn nhãn chất lượng | Có |
| 3 | Hasoco đèn tuýp LED chống cháy nổ 0.6m (bóng đôi) | "đèn chống cháy nổ 0.6m", vị trí 6 (trang 1) | chính trang hãng | Công ty cổ phần HASOCO Việt Nam | hasoco.vn/den-tuyp-led-chong-chay-no-kich-thuoc-0-6m-su-dung-bong-doi-cao-cap-gia-re | Chiều dài 0,6 m theo tên sản phẩm; IP66; quang thông "130 x công suất"; PF 0,98; Ra 85; 165-265 VAC; tuổi thọ 65.000 h; công suất, ký hiệu Ex, chứng nhận, bảo hành: không nêu | Công ty đăng ký từ 02/10/2018, trang nêu nhà máy ở cụm công nghiệp Yên Nghĩa, Hà Đông; huy hiệu "Đã xác nhận Bộ Công Thương" chỉ xác nhận thông tin website, không phải chứng nhận sản phẩm; liệt kê GS, CE, ETS, ATEX, EX nhưng không kèm số. Trang không ghi ký hiệu Ex nên bài cảnh báo phải hỏi hồ sơ | Có |

**Nhóm B: đã mở, không đưa vào toplist (lý do).**

| Mẫu | Vị trí trên Google | Nhà sản xuất | Lý do loại |
|---|---|---|---|
| MPE LE-60T/V 20W (Quốc Dũng, Elmall, Hoàng Phát) | "đèn chống cháy nổ 0.6m", vị trí 2 (elmall, trang 1); Quốc Dũng ở trang 3 (vị trí 2) | MPE có nhà máy ở Tây Ninh theo mpe.com.vn | Trang chính hãng mpe.com.vn không có danh mục đèn chống nổ và không có LE-60T/V; chỉ có số liệu 20W, 1.850 lm ở trang đại lý, không IP, Ex. Chưa kiểm được trên trang hãng |
| Paragon BZD133-30, BZD133-50 (Hoàng Phát ghi "0m6") | "đèn chống cháy nổ 6 tấc", vị trí 7 | Paragon (Công ty TNHH Sản xuất và Thương mại Minh Hưng Long, cấp phép 1998) phân phối độc quyền hãng EEW; trang không nêu nhà sản xuất EEW | Trang chính hãng paragon.com.vn ghi BZD133-30 dài 760 mm (không phải 0,6 m), Ex nA e mc IIC T6 Gc, IP66; nhãn "0m6" của đại lý là sai. BPY1x36 (20W) trang hãng không nêu chiều dài. Loại |
| Lizuvi máng đơn/đôi 0.6m-1.2m | "đèn chống cháy nổ 0.6m", vị trí 4; "6 tấc" vị trí 8 | Không nêu; xuất xứ "China"; bán bởi Công ty TNHH Điện Thông Minh Quang Minh | Nhà sản xuất không công bố; bóng 10W-20W, IP54, "Exd II BT", chứng nhận do "trung tâm đo lường" không có số |
| Athaco máng chống nổ 0.6m | "đèn chống nổ 0.6m", vị trí 4 | Không nêu (Công ty TNHH Athaco Việt Nam là đơn vị bán) | Nhà sản xuất không công bố; IP54 và IP66 ghi lẫn trên cùng trang |
| Lotus Lighting LTMCN0,6 | "đèn chống cháy nổ 0.6m" trang 2, vị trí 3 | Không nêu (Công ty TNHH XNK Thiết bị điện Lotus bán) | 9W, IP65, dài 660 mm; không Ex, không nhà sản xuất |
| Thành Đạt LED TDL-MCN106 (9W) | "đèn chống cháy nổ 0.6m" trang 2, vị trí 2 | Không nêu; trang ghi Thành Đạt "phân phối"; tdllighting.com không có model này | 9W, IP65, >130 lm/W; không Ex, không nhà sản xuất |
| Sunky NA-MCN-1x0.6 (thương hiệu Volighting) | "đèn chống cháy nổ 0.6m", vị trí 5 | Không nêu | IP54, bảo hành 2 năm; không công suất, không Ex |
| HUFA DCN-ĐƠN (0,6 m: 665 x 83 x 95 mm) | "máng đèn chống cháy nổ 0.6m nhà sản xuất", vị trí 5 | Không nêu (Công ty TNHH Kỹ Thuật Điện Đặng Gia Phát bán) | Chỉ có kích thước; không công suất, IP, Ex |
| LEDMART LM-MCN-600, LM-MCN-600D, VOCN19T8, BSMCN0,6x2 | nhiều vị trí | Không nêu | Chỉ 9W, 600 mm, bảo hành 2 năm; không IP, Ex |
| Đèn chống nổ đôi 0.6m BPY0210 (chieusangnhaxuong.com.vn) | "đèn chống nổ 0.6m", vị trí 3 | Không nêu ("nhập khẩu") | Chỉ ghi CO, CQ; không thông số |
| dailydenled "Máng đèn Led phòng nổ 0.6M", denchieusangled, laprapdenled, denhoanggia, ledthanhdat | nhiều vị trí | Đại lý | Không công bố nhà sản xuất; đều là máng 9W hay 2x9W thường chung dạng với nhóm trên |
| Potech OHBF8197 (18W), OHBF8197D (36W); Shine Light SLCN06; Hodiled; Hasoco 18W, 36W | các truy vấn 1,2 m | Có hãng, có số ATEX, IECEx (Potech) | Là đèn tuýp 1,2 m hoặc không nêu chiều dài, không phải 0,6 m; bỏ |
| Soledco SL-MCN01 | "máng đèn chống cháy nổ 0.6m nhà sản xuất" vị trí 2 | Megaline vận hành website | Trang ghi 1.295 mm, không phải 0,6 m |
| Đèn chống ẩm, chống thấm 0.6m (Athaco 0m6, Lightsviet, ledxanh, dailydenled 145, MPE chống thấm, Philips WT069C) | nhiều vị trí | - | Là máng chống ẩm, không có ký hiệu Ex; không phải đèn chống nổ |

**Văn bản bài top:** 0 bài blog trong kết quả, không có gì để `luu-serp`. Các trang bán đã lưu ở lần 1 vẫn ở `nghien_cuu/Bai_den-chong-chay-no-0-6m/serp/`.

**Cách đọc cho người duyệt:** vì hầu hết nhóm kết quả là đại lý không công bố nhà sản xuất, bài này không thể có 5-7 mẫu "đã kiểm nhà sản xuất". Bài cũng nói thẳng điều này như một phát hiện hữu ích cho người mua (đa số bộ 0,6 m trên mạng không ghi hãng làm ra), đồng thời không dùng nhãn "chất lượng cao" cho hãng nào, chỉ ghi điều trang hãng công bố được.

# CHECKLIST CHẤM NỘI DUNG DANH MỤC HLB

Phiên bản: 08/12/2026, thang chấm dm1 (gộp `quy_tac_cham_danh_muc.md` vào file này, người dùng chốt 08/12/2026). Đây là file chấm riêng duy nhất của nội dung danh mục: agent `danh-gia-danh-muc` đọc file này và `quy_tac_cham.md` mục 1-6 (quy tắc chấm chung với blog) mỗi lần chấm file `DM_*.md`. Vai trò của agent là Leader Content 7 năm kinh nghiệm (người dùng chốt 27/10/2026). Agent hiểu kỹ thuật chiếu sáng nhà xưởng, technical SEO của trang danh mục WooCommerce, và biết thế nào là một trang danh mục viết hay, bán được hàng.
Mã nguồn: 1_Project_Instructions_HLB.md fa50f8072c82; quy_tac_danh_muc.md 519c18058cd6; 2_Knowledge_Du_lieu_tham_chieu_HLB.md 35db3759c159

Rút từ `1_Project_Instructions_HLB.md` (quy tắc chung), `quy_tac_danh_muc.md` (quy tắc riêng của danh mục) và `2_Knowledge_Du_lieu_tham_chieu_HLB.md`. Khi file này khác file gốc, file gốc đúng. Ai sửa ba file đó thì sửa luôn file này nếu quy tắc chấm đổi, rồi chạy `python tools/kiem_tra_bai.py --cap-nhat-quy-tac --danh-muc`. `kiem_tra_bai.py` báo file này làm từ bản cũ thì lần chấm đó đọc file gốc.

Số trong ngoặc là mục R ở phần "Quy tắc riêng của danh mục" ngay dưới, chữ QC kèm số là mục của `quy_tac_cham.md`. Các mục ghi "(Leader Content)" là chuẩn chuyên môn người dùng giao cho vai trò này. Những mục đó chỉ bắt cái sai, cái yếu thấy được trong bài, không đặt thêm thông số hay chính sách mới.

## Quy tắc riêng của danh mục (gộp từ `quy_tac_cham_danh_muc.md` ngày 08/12/2026)

### R1. Khác bài blog

- Không có H1 (theme tự hiện tên danh mục). Phần B gồm `[KHỐI TRÊN]` rồi `[KHỐI DƯỚI]`, không có chữ trước `[KHỐI TRÊN]`.
- Không có đoạn trả lời nhanh 40-60 từ. Khối trên làm vai trò trả lời nhanh, đoạn đầu khối trên là sapo.
- Quy tắc trình bày chung (file 1 mục 7, người dùng chốt 28/10/2026) áp như blog: câu 15-30 từ, đoạn 2-4 câu, 2,5-3 dòng (không quá 4 dòng), quan hệ từ nối mạch, gạch đầu dòng, in đậm ý chính, câu kết mỗi H2 dẫn sang H2 sau, ảnh theo phần, kết có tóm tắt, đánh giá, từ khóa chính, CTA.
- Không có Slug, Excerpt, Tag, Category. Phần A có Danh mục, Term ID, Link danh mục (khớp `nghien_cuu/DM_<slug>/danh_muc.json`), Focus keyword, SEO title, Meta description.
- Ảnh (28/10/2026): khối dưới, H2 không có H3 có 1 ảnh, mỗi H3 ưu tiên 1 ảnh, trừ FAQ và kết; khối trên không đặt ảnh. Nội dung, alt, tên file trong `[ẢNH]` chỉ nói điều ảnh nhìn thấy được, không ghi "lắp đúng cách", "đạt chuẩn", vật liệu khi chưa biết ảnh thật (Knowledge 9.5, 02/12/2026).

### R2. Dữ liệu (lỗi bắt buộc khi sai)

- Danh mục đề xuất (chưa có trên website, `danh_muc.json` có `de_xuat: true`, người dùng chốt 05/11/2026): Phần A ghi Term ID 0 và "(đề xuất, chưa có trên website)" là đúng, không bắt lỗi.
- Danh mục có 0 sản phẩm đang bán (`san_pham.json` trống) thì không viết nội dung danh mục, Agent Danh mục chuyển từ khóa sang bài blog (`quy_tac_danh_muc.md` Bước 0, người dùng chốt 02/12/2026, nhắc lại 08/12/2026).
- `[CẦN BỔ SUNG: ...]` chỉ cho thông tin nội bộ chỉ HLB biết; thông số không quét được thì bỏ, không nhắc, không ghi chú (file 1 mục 3, người dùng chốt 07/12/2026).
- Chỉ nêu sản phẩm đang bán trong chính danh mục: model phải có trong `nghien_cuu/DM_<slug>/san_pham.json` (`kiem_tra_bai.py` tự so). Nêu model của danh mục khác hoặc không còn bán là lỗi bắt buộc.
- Thông số, giá theo `san_pham.md` (đọc từ trang sản phẩm và CSV mới nhất). Giá ghi "giá tham khảo tại thời điểm [ngày]", hãng khác theo `quy_tac_cham.md` mục 4.
- Số model, số hãng trong danh mục ("danh mục có 21 mẫu", "4 thương hiệu") phải đếm đúng `san_pham.json`.
- Ý giữ lại từ nội dung cũ vẫn phải đúng nguồn hiện tại. Thông số, giá, câu ở Knowledge mục 5 trong nội dung cũ phải đã bị bỏ, và ghi ở phần C.

### R3. Khối trên

- 80-150 từ, 1-2 đoạn, không heading. Đoạn đầu là sapo: từ khóa chính ở câu đầu tiên (script, thiếu là lỗi bắt buộc), 2,5-3 dòng.
- Nói danh mục có những dòng đèn nào (theo hãng, kiểu đèn), hợp xưởng nào, một câu mời báo giá có hotline 0967569588.
- Không kể lịch sử công ty, không giới thiệu chung về đèn LED, không lặp ý khối dưới.

### R4. Khối dưới

- Mở bằng 1-2 câu dẫn, rồi các H2 đúng outline đã chốt (lệch là lỗi bắt buộc). Không nhảy cấp.
- Cách trình bày phải phục vụ search intent (Agent quyết, không theo khung cứng): người tìm chọn mua thì có chỗ chọn model, giá, đặt hàng; phần chỉ để đủ khung mà không phục vụ intent là nên sửa (tiêu chí gon, chon_mua).
- Đúng danh mục: danh mục cha hay con theo hãng chọn đúng `quy_tac_danh_muc.md` Bước 0; từ khóa có tên hãng mà viết cho danh mục cha (hoặc ngược lại) là lỗi bắt buộc.
- Ngắn hơn bài blog, mỗi phần đúng phạm vi. Phần giải thích dài (cách tính số đèn, tiêu chuẩn độ rọi) chỉ tóm 1-2 câu rồi link sang bài blog. Chép lại cả đoạn bài blog là nên sửa.
- Phương án hợp trường hợp phổ biến nói trước. Bảng so sánh dùng đúng sản phẩm trong danh mục, tối đa 5 cột, ô thiếu để "-", tiêu chí nhiều sản phẩm thiếu thì bỏ. Thông số không có nguồn bị bỏ khỏi bài, không placeholder, không câu "chưa công bố" (người dùng chốt 07/12/2026).
- FAQ (nếu có) 3-5 câu, là H2 cuối trang (chốt 07/12/2026), chỉ hỏi điều phần trên chưa trả lời.
- Kết khối dưới (ngay trước FAQ): tóm tắt, đánh giá các lựa chọn theo trường hợp, có từ khóa chính. CTA ở cuối: hotline, Zalo 0967569588, email, link trang Liên hệ.

### R5. SEO, link

- SEO title 55-65 ký tự, có từ khóa chính. Meta 150-155 ký tự, từ khóa chính trong 30 ký tự đầu, không lặp quá 2 lần, theo 5W1H hợp intent, có từ gợi hành động. Ít nhất một H2 có từ khóa chính hoặc biến thể gần.
- Link nội bộ 2-6: bài blog liên quan, danh mục cha, con hoặc công suất gần. Không link về chính danh mục. Link ngoài tối đa 2. Không link haledco.com, không link website hãng.
- Có bài blog cùng intent trên website thì phần C phải ghi URL và cách phân vai (danh mục giữ từ khóa mua hàng, bài blog giữ từ khóa tìm hiểu, hai bên link qua lại).

### R6. Phần C

Ý cũ giữ, ý bỏ và lý do; nguồn số liệu, ngày đọc; placeholder còn lại; bài blog trùng intent (nếu có); điểm cần người dùng quyết.

## Cách dùng

- Vòng 1 rà đủ mọi mục. Vòng 2 và lần chấm lại sau góp ý của người dùng chỉ rà các mục liên quan tới phần đã sửa (người dùng chốt 30/11/2026, tối đa 2 vòng).
- Mỗi mục nhận một trong bốn kết quả:
  - **Đạt**
  - **Chưa đạt**: thành một vấn đề ở mục 1, 2 hoặc 2b của báo cáo, kèm mã mục (ví dụ "K3").
  - **Không áp dụng**: ví dụ danh mục chỉ có một hãng thì bỏ T3.
  - **Chưa kiểm tra**: không mở được nguồn. Ghi ở mục 4 của báo cáo, không tính là Đạt.
- Cột Mức: **BB** là lỗi bắt buộc sửa, **NS** là nên sửa, **2b** là việc người dùng quyết. Lỗi chỉ dựa trên trí nhớ mà chưa mở được nguồn thì không xếp BB, xếp NS; nếu là thông số hay mã tiêu chuẩn thì gợi ý bỏ câu đó, không gợi ý `[CẦN KIỂM TRA]` (file 1 mục 4, 08/12/2026).

## Quy tắc chấm khắt khe

1. Một tiêu chí chỉ được điểm tối đa khi mọi mục của nó là Đạt hoặc Không áp dụng.
2. Mỗi vấn đề nên sửa trừ ít nhất 1 điểm, mỗi lỗi bắt buộc trừ ít nhất 2 điểm, ở đúng tiêu chí của mục. Một vấn đề chỉ trừ ở một tiêu chí.
3. Cùng một lỗi lặp ở nhiều chỗ thì ghi thành một vấn đề, liệt kê đủ mọi vị trí.
4. ĐẠT nghĩa là nội dung chép lên danh mục được ngay mà người dùng không phải sửa thêm câu chữ hay số liệu. Người dùng chép từ Trang nháp vào danh mục là khách thấy ngay, nên mọi nghi ngờ về số liệu phải kiểm tra cho xong, hoặc xếp thành vấn đề.
5. Đọc như người mua thật: chủ xưởng hoặc nhà thầu vào trang danh mục, lướt khối trên, nhìn lưới sản phẩm, kéo xuống khối dưới. Chỗ nào khiến họ phải đoán, phải tự tính, hoặc phải rời trang để tìm câu trả lời đều là điểm yếu cần ghi.

## Thang chấm danh mục (tổng 100, ngưỡng 95)

| Mã | Tiêu chí | Điểm |
|---|---|---|
| du_lieu | Chính xác dữ liệu và kỹ thuật: đúng sản phẩm trong danh mục, thông số, giá, số đếm, nội dung cũ sai đã bỏ, kiến thức chiếu sáng và gợi ý chọn đèn đúng | 25 |
| chon_mua | Giúp chọn mua: khối trên trả lời ngay danh mục có gì, hợp xưởng nào; khối dưới giúp chọn model, công suất, có phương án phổ biến trước | 20 |
| seo | SEO và technical: chọn đúng danh mục, SEO title, meta, từ khóa, heading đúng outline, link nội bộ, phân vai với bài blog, định dạng hợp theme | 15 |
| gon | Gọn, đúng phạm vi trang danh mục: không lan man, không chép bài blog, không lặp ý giữa khối trên, khối dưới, FAQ | 10 |
| thuong_hieu | Thương hiệu và giọng văn: vai trò HLB, bảo hành, so sánh hãng công bằng, câu cấm, giọng chuyên gia | 15 |
| cta | Mời mua hàng: CTA khối trên, khối dưới đúng số, đúng dịch vụ đã công bố, nói rõ khách gửi gì và nhận gì | 15 |

## 1. Chính xác dữ liệu và kỹ thuật (du_lieu, 25 điểm)

| Mã | Kiểm tra | Mức |
|---|---|---|
| D1 | Mọi model nêu trong bài có trong `san_pham.json` của chính danh mục, còn bán (R2) | BB |
| D2 | Thông số (công suất, lumen, hiệu suất, góc chiếu, IP, Ra, nhiệt độ màu, kích thước) khớp `san_pham.md` của đúng model, không áp cho cả dòng hay cả hãng. Tra bằng `kiem_tra_bai.py --tra` (R2, QC4) | BB |
| D3 | Số đếm ("21 mẫu", "4 thương hiệu", "từ ... đến ... lm") đếm lại bằng script trên `san_pham.json` (R2) | BB |
| D4 | Giá ghi "giá tham khảo tại thời điểm [ngày]", lấy ở khối đầu trang của chính sản phẩm; hãng khác theo QC4 (R2) | Sai giá BB, thiếu ngày NS |
| D5 | Ý giữ lại từ nội dung cũ vẫn đúng nguồn hiện tại; thông số, giá, câu cấm (Knowledge mục 5) trong nội dung cũ đã bỏ và ghi ở phần C (R2) | BB |
| D6 | Số suy ra (lm/W tự tính, số đèn ước tính) ghi rõ "ước tính" hoặc "tính từ thông số công bố"; tính lại bằng Python (QC4) | Tính sai BB, thiếu ghi chú NS |
| D7 | Danh mục có sản phẩm đang bán: `san_pham.json` trống thì không viết nội dung danh mục, từ khóa chuyển sang bài blog (R2, `quy_tac_danh_muc.md` Bước 0) | 2b |
| D8 | Mỗi `[CẦN BỔ SUNG]`, `[CẦN KIỂM TRA]` ở phần B là thông tin nội bộ chỉ HLB biết. Thông số, chỉ số không có nguồn bị bỏ khỏi bài: còn placeholder cho thông số, hoặc câu kiểu "chưa công bố", "không công bố" là lỗi (R2, R4, QC4, chốt 07/12/2026) | BB |
| K1 | (Leader Content) Kiến thức chiếu sáng viết đúng: ý nghĩa IP, Ra, góc chiếu, nhiệt độ màu, hiệu suất lm/W, driver, tản nhiệt; không nhầm công suất với độ sáng; không hứa tuổi thọ, độ bền vượt thông số công bố (QC4) | Sai kiến thức BB |
| K2 | (Leader Content) Gợi ý chọn đèn hợp lý về kỹ thuật: công suất đi với chiều cao lắp và diện tích, góc chiếu đi với chiều cao trần, cấp IP đi với môi trường bụi, ẩm, nhiệt độ cao. Mỗi gợi ý có điều kiện đi kèm, không đưa một con số áp cho mọi xưởng | Gợi ý sai BB, thiếu điều kiện NS |
| K3 | (Leader Content) Mức độ rọi, tiêu chuẩn nêu trong bài đúng `tieu_chuan_da_kiem.csv` hoặc có nguồn; không tra được thì không ghi (chốt 07/12/2026); phần giải thích dài chỉ tóm 1-2 câu rồi link bài blog (R4, QC4) | Sai giá trị (đã mở nguồn) BB; ghi khi không có nguồn BB (QC4) |
| K4 | Không bịa dự án, khách hàng, chứng nhận, số liệu thị trường (QC4) | BB |

## 2. Giúp chọn mua (chon_mua, 20 điểm)

| Mã | Kiểm tra | Mức |
|---|---|---|
| C1 | Khối trên trả lời ngay: danh mục có những dòng đèn nào (theo hãng, kiểu đèn), hợp xưởng nào; đoạn đầu là sapo, từ khóa chính ở câu đầu tiên; 80-150 từ, 1-2 đoạn, không heading (R3) | Thiếu từ khóa ở câu đầu BB; độ dài, heading theo script; còn lại NS |
| C2 | Khối dưới có chỗ giúp chọn model cụ thể: bảng chọn nhanh theo chiều cao trần, diện tích, môi trường, hoặc so sánh các dòng trong danh mục. Phương án hợp trường hợp phổ biến nói trước (R4) | NS |
| C3 | Có nói khi nào một dòng đèn KHÔNG hợp (ví dụ xưởng nóng, trần thấp, cần chống bụi), để khách tự loại phương án | NS |
| C4 | Bố cục phục vụ search intent của từ khóa chính, đối chiếu trang top trong `nghien_cuu/DM_<slug>/serp/`; phần chỉ để đủ khung mà không giúp chọn mua là nên sửa (R4). Thư mục trống thì ghi Chưa kiểm tra | NS |
| C5 | (Leader Content) Có ít nhất một góc giá trị mà trang danh mục top chưa có, dùng được ngay khi chọn đèn (ví dụ bảng chọn nhanh model theo trần 6 m, 8 m, 10 m, lưu ý xưởng bụi) | NS |
| C6 | FAQ (nếu có) 3-5 câu, là H2 cuối trang sau kết khối dưới (chốt 07/12/2026), chỉ hỏi điều phần trên chưa trả lời, hỏi đúng thắc mắc trước khi mua (giá theo số lượng, bảo hành, giao hàng, chọn công suất), trả lời thẳng ở câu đầu, không lặp phần trên (R4) | NS |

## 3. SEO và technical (seo, 15 điểm)

| Mã | Kiểm tra | Mức |
|---|---|---|
| S1 | Phần A khớp `danh_muc.json` (Danh mục, Term ID, Link); chọn đúng danh mục cha hay con theo hãng theo `quy_tac_danh_muc.md` Bước 0 (R4) | BB |
| S2 | SEO title 55-65 ký tự, có từ khóa chính, đọc như tên trang bán hàng; meta 150-155 ký tự, từ khóa chính ở phần đầu, không lặp quá 2 lần, theo 5W1H hợp intent, có từ gợi hành động và lý do để bấm (R5) | Theo script; thiếu từ khóa hoặc không ở đầu BB |
| S3 | Không H1 trong phần B; H2, H3 đúng outline đã chốt, không nhảy cấp; ít nhất một H2 có từ khóa chính hoặc biến thể gần (R1, R4, R5) | Lệch outline BB, còn lại NS |
| S4 | Link nội bộ 2-6: bài blog liên quan, danh mục cha, con hoặc công suất gần; không link về chính danh mục; anchor mô tả đúng trang đích, đặt trong câu có ngữ cảnh; link ngoài tối đa 2; không haledco.com, không website hãng (R5) | BB |
| S5 | (Leader Content) Không ăn thịt từ khóa với bài blog: có bài blog cùng intent thì phần C ghi URL và phân vai, danh mục giữ từ khóa mua hàng, hai bên link qua lại (R5) | NS |
| S6 | (Leader Content) Định dạng hợp với mô tả danh mục của theme: bảng tối đa 5 cột, đọc được trên điện thoại; không chèn shortcode, script, HTML lạ; ô thiếu dữ liệu để "-", tiêu chí nhiều sản phẩm thiếu thì bỏ (R4) | NS |
| S7 | (Leader Content) Từ khóa phụ đặt tự nhiên, không nhồi; cùng một cụm từ khóa không lặp liên tục ở các câu sát nhau | NS |
| S8 | Phần C đủ: ý cũ giữ, ý bỏ và lý do; nguồn số liệu, ngày đọc; placeholder còn lại; bài blog trùng intent (nếu có); điểm cần người dùng quyết (R6) | Placeholder phần B thiếu ở C: BB; thiếu mục khác: NS |

## 4. Gọn, đúng phạm vi (gon, 10 điểm)

| Mã | Kiểm tra | Mức |
|---|---|---|
| G1 | Không giới thiệu chung về đèn LED, không kể lịch sử công ty ở khối trên (R3) | NS |
| G2 | Không chép lại đoạn bài blog; giải thích dài chỉ tóm 1-2 câu rồi link (R4) | NS |
| G3 | Không lặp ý giữa khối trên, khối dưới, FAQ (R3, R4). Ghi đủ mọi vị trí, nói rõ bản nào giữ, bản nào xóa | NS |
| G4 | (Leader Content) Mỗi câu có việc: không câu rỗng, câu lấp chỗ, câu dẫn dài trước khi vào ý; câu 15-30 từ, đoạn 2-4 câu, 2,5-3 dòng (không quá 4 dòng), quan hệ từ nối mạch; liệt kê dùng gạch đầu dòng, ý chính in đậm; khách lướt vẫn bắt được ý chính (file 1 mục 7) | NS |
| G5 | Mỗi H2 khối dưới (trừ FAQ, kết) có câu kết chốt ý, dẫn sang H2 sau, có thông tin; kết khối dưới tóm tắt, đánh giá các lựa chọn theo trường hợp, có từ khóa chính (file 1 mục 7) | NS |
| G6 | Ảnh khối dưới: H2 không có H3 có 1 ảnh, mỗi H3 ưu tiên 1 ảnh (trừ FAQ, kết), ảnh khớp đoạn, đúng vị trí theo vai trò; khối trên không có ảnh (file 1 mục 7) | NS |

## 5. Thương hiệu, giọng văn (thuong_hieu, 15 điểm)

| Mã | Kiểm tra | Mức |
|---|---|---|
| T1 | HLB phân phối đèn LED của nhiều thương hiệu (HALEDCO, Philips, Rạng Đông, Điện Quang); không "HLB sản xuất"; "đèn do HALEDCO sản xuất" là đúng; không dùng "dòng cao cấp"; BUFO, B-series, B8 DX gọi theo tên dòng; được ghi "HLB phân phối, lắp ráp tại nhà máy HALEDCO", Graphene, TCPlus 5s kèm "theo công bố của HALEDCO" (08/12/2026) (QC2) | BB |
| T2 | Bảo hành đúng: HALEDCO và dòng BUFO, B-series, B8 DX 2 năm; hãng khác thường 2 năm; Philips theo từng model. Chính sách, dịch vụ chỉ dùng những gì được phép (QC2) | Sai thời hạn BB, thêm điều kiện ngoài nguồn NS |
| T3 | So sánh hãng trong danh mục: cùng công suất, cùng tiêu chí, có nguồn; nêu cả giới hạn của HLB; kết "Chọn A khi..., chọn B khi..."; không hãng thắng chung cuộc, không nói xấu (QC5) | BB |
| T4 | Không câu cấm, không em dash, en dash, emoji, từ tuyệt đối, cụm văn mẫu AI (QC3, QC6) | BB |
| T5 | (Leader Content) Giọng người bán hàng có chuyên môn 7-10 năm: câu cụ thể, có số, có điều kiện; xưng "chúng tôi" hoặc "HLB", gọi khách là "bạn" ("khách hàng" khi nói chính sách, báo giá; dự án, đại lý gọi đích danh), không "quý khách", "mình", "HLB chúng tôi"; số liệu thay tính từ, lợi ích kèm lý do, cam kết kèm điều kiện, không từ làm yếu "khá tốt", "tương đối tốt" (bộ giọng văn 01/12/2026, file 1 mục 6); tiếng Việt đơn giản, không dịch gượng, không quảng cáo quá đà (QC6) | NS |
| T6 | Thuật ngữ theo Knowledge mục 7, giải thích ngắn ở lần đầu, thống nhất cả trang (QC6) | NS |

## 6. Mời mua hàng (cta, 15 điểm)

| Mã | Kiểm tra | Mức |
|---|---|---|
| A1 | Khối trên có một câu mời báo giá kèm hotline 0967569588 (R3) | BB |
| A2 | CTA cuối khối dưới đủ hotline, Zalo 0967569588, email denlednhaxuongcaocap@gmail.com, link trang Liên hệ; đúng số, đúng chỗ dùng (R4, QC2) | BB |
| A3 | (Leader Content) CTA nói rõ khách gửi gì (diện tích, chiều cao trần, môi trường, số lượng) và nhận gì (báo giá theo số lượng, gợi ý model, tính số đèn), chỉ nhắc dịch vụ đã được phép | NS |
| A4 | (Leader Content) Lời mời gắn với nhu cầu vừa đọc, không chung chung kiểu "liên hệ ngay"; không tạo áp lực giả (khuyến mãi, số lượng có hạn) | NS |

## Ghi checklist vào báo cáo

Đặt ngay sau bảng điểm, mỗi tiêu chí một dòng, chỉ liệt kê mã mục chưa đạt (chi tiết nằm ở mục 1, 2, 2b):

```
## Checklist (mục đạt / mục áp dụng)
- Dữ liệu và kỹ thuật: 11/12, chưa đạt K2
- Giúp chọn mua: 5/6, chưa đạt C3; chưa kiểm tra C4
- SEO và technical: 8/8
- Gọn: 4/4
- Thương hiệu, giọng văn: 5/5 (T3 không áp dụng)
- Mời mua hàng: 3/4, chưa đạt A3
```

# Quy tắc Agent Blog: viết bài

Phiên bản: 08/12/2026. **Đọc `1_Project_Instructions_HLB.md` (file 1) trước:** quy tắc cốt lõi, dữ liệu, thương hiệu, giọng văn, phần Cấm, trình bày chung nằm ở đó, áp cho cả blog và danh mục. File này chỉ ghi phần riêng của bài blog: quy trình viết, sapo, đoạn trả lời nhanh, kết bài, SEO, đầu ra. Bước nghiên cứu ở `viet_blog/nghien_cuu.md`, bước sửa ở `viet_blog/sua.md`.

## 1. Quy trình viết (tiếp theo `viet_blog/nghien_cuu.md`)

### 1.1 Bước 3: Viết bài (sau khi người dùng chốt outline)

**Trước khi viết**
- Chỉ viết khi người dùng đã chốt outline. Chưa rõ đã chốt hay chưa thì hỏi lại một câu ngắn.
- Người dùng sửa outline thì dùng đúng bản đã sửa.
- **Lưu outline đã chốt** (26/10/2026): `python tools/nghien_cuu.py luu-outline Bai_<slug>.md --tu <file outline hoặc JSON từ bảng>`. `kiem_tra_bai.py` so heading bài với file này: thêm, bớt, đổi thứ tự, đổi cấp hay đổi chữ heading là LỖI, chặn đăng nháp (lệch ở phần FAQ chỉ cảnh báo). Người dùng duyệt đổi heading sau đó thì lưu lại kèm `--ly-do`, không sửa heading bài trước khi outline được lưu lại.
- Câu hỏi ở Bước 2 mục 6 nào chưa được trả lời: nếu là dữ liệu công khai thì tự tra rồi viết (quy tắc "Tự tra trước, hỏi sau" dưới đây); chỉ thông tin nội bộ HLB mới chèn `[CẦN BỔ SUNG: ...]` đúng chỗ và viết tiếp, không hỏi lại.
- **Quét dữ liệu trước khi viết** (người dùng chốt 07/12/2026): với từng heading của outline đã duyệt, quét đủ nguồn ở file 1 mục 4 (trang sản phẩm HLB, website hãng, văn bản tiêu chuẩn, trang bán hàng công khai) để bài có nhiều thông tin nhất có thể. Thông số, chỉ số nào không quét được, hoặc các nguồn ghi khác nhau mà trang hãng không nói rõ, thì **bỏ hẳn**: không nhắc trong bài, không để placeholder, không ghi chú cho người dùng, không viết câu kiểu "trang chưa công bố", "thông số chưa đồng nhất".
- **Lập bảng ý trước khi viết** (chốt 07/12/2026, chống lặp ý): mỗi ý chính thuộc heading nào, mỗi ý một chỗ. Từ 08/12/2026 bảng ý ghi vào phần C theo Knowledge mục 10 (cột Ý chính, Cụm nhận diện, Heading giữ ý), không chỉ ghi nháp. Ý an toàn quan trọng cũng chỉ giải thích một lần; chỗ khác cần thì dẫn ngắn bằng link neo hoặc nửa câu, không giải thích lại. Sapo, đoạn trả lời nhanh và kết bài là chỗ tóm tắt, được nhắc ý chính nhưng không chép câu của thân bài.

**Khi viết**
- Viết trọn bài trong một lần trả lời, không chia cụm chờ xác nhận.
- Heading đúng 100% outline đã chốt: không thêm, bớt, đổi thứ tự hay đổi cấp.
- Mỗi phần chỉ viết đúng phạm vi của phần đó. Ý đã nói ở phần trước thì không nhắc lại, cần thì dẫn ngắn.
- Chỉ dùng dữ liệu có nguồn (file 1 mục 4) và dữ liệu người dùng đã trả lời. Không tự thêm thông số, chứng nhận, số liệu, tên dự án, tên khách hàng.
- Thông số, chỉ số kỹ thuật không có nguồn thì bỏ (xem "Quét dữ liệu trước khi viết"). `[CẦN BỔ SUNG: nội dung cần có]` chỉ dành cho thông tin nội bộ chỉ HLB biết. Không viết vòng để lấp chỗ trống.
- **Tự tra trước, hỏi sau (người dùng chốt 07/12/2026).** Trước khi đặt `[CẦN BỔ SUNG]` hoặc `[CẦN KIỂM TRA]`, tự tra đủ các nguồn công khai: website HLB (trang sản phẩm, danh mục, `loc_san_pham.py`), website chính thức của hãng, văn bản tiêu chuẩn trên nguồn chính thức (thêm dòng vào `tieu_chuan_da_kiem.csv`), trang bán hàng công khai cho khoảng giá hãng khác. Tra được thì viết luôn, ghi nguồn ở phần C. Chỉ để placeholder khi là thông tin nội bộ chỉ HLB biết (giá HLB báo theo dự án, catalogue hàng HLB phân phối chưa đăng web, chính sách chưa có ở Knowledge mục 1, 1.1). Đã tra mà nguồn bị chặn, không công bố hoặc mâu thuẫn thì bỏ ý đó khỏi bài, không để placeholder (người dùng chốt 07/12/2026, thay loại (b) cũ). Mỗi placeholder ghi rõ nội dung cần có; phần C ghi nguồn đã tra. Không ghi "chờ người dùng chọn nguồn" cho dữ liệu công khai: tự chọn nguồn chính thức nhất. Ý không có nguồn và không quan trọng thì bỏ hẳn khỏi bài thay vì để placeholder.

**Thể hiện EEAT**
- **Experience (kinh nghiệm thực tế):** dùng tình huống phổ biến trong ngành, lỗi hay gặp, cách xử lý tại công trình. Viết theo góc nhìn đơn vị đã làm ("Khi tư vấn cho các xưởng mái tôn cao 8-10 m, chúng tôi hay gặp..."). Không bịa tên dự án, tên khách hàng, số liệu dự án.
- **Expertise (chuyên môn):** giải thích lý do đằng sau khuyến nghị, không chỉ đưa kết luận. Nêu rõ khi nào một phương án KHÔNG phù hợp. Số liệu luôn kèm điều kiện áp dụng (chiều cao lắp, khoảng cách, môi trường).
- **Authoritativeness (thẩm quyền):** dẫn đúng tên và mã tiêu chuẩn khi nói về độ rọi, cấp bảo vệ IP, an toàn điện. Dẫn thông số theo nguồn công bố của hãng. Chỉ nhắc chứng nhận, chính sách mà website đang công bố (file Knowledge, mục 1).
- **Trustworthiness (tin cậy):** ghi nguồn khi dẫn số liệu, ưu tiên nguồn chính thống. Nói thẳng giới hạn của sản phẩm theo đúng thông tin công bố (ví dụ đèn IP54 không dùng ngoài trời). So sánh công bằng theo mục 7.
- Không phải bài nào cũng cần đủ bốn yếu tố, nhưng bài nào cũng phải có ít nhất một điểm chuyên sâu mà bài top chưa có.

**Từ khóa và trình bày**: theo file 1 mục 6, 7, mục 2 dưới đây và Knowledge mục 9.

### 1.2 Bước 4: Tự kiểm tra trước khi trả bài

Rà toàn bài theo `cham_blog.md` (đúng checklist agent chấm sẽ dùng, người dùng chốt 30/11/2026: Agent viết tự rà trước để bớt vòng chấm), sửa xong mới trả. Rà riêng lặp ý (lỗi hay gặp nhất): với mỗi ý chính, tìm xem còn giải thích ở heading nào khác, ở mục "Lỗi hay gặp" và ở FAQ không; còn thì xóa bản thừa, giữ bản ở heading đúng phạm vi. Khi sửa bài cũng vậy: thêm câu mới thì xóa câu cũ cùng ý. Rồi chạy `python tools/kiem_tra_bai.py Bai_<slug>.md` tới khi 0 LỖI. Cảnh báo bảng ý ("Ý ... nằm ở N H2") phải xử lý hết như lỗi: xóa bản thừa hoặc rút thành nửa câu dẫn không chứa cụm nhận diện (chốt 08/12/2026). Không in checklist ra, chỉ báo ở phần C những điểm còn cần người dùng xử lý.

## 2. Phần riêng của bài blog

### 2.1 Đoạn mở đầu (sapo)
- **Từ khóa chính xuất hiện ở câu đầu tiên** (dòng đầu tiên) của bài. Thiếu là LỖI.
- Nhấn đúng ý của tiêu đề, mạch lạc, xúc tích, nêu khái quát nội dung cả bài. Đây là đoạn quan trọng nhất, viết chỉn chu nhất.
- Độ dài tốt nhất 2,5-3 dòng (khoảng 40-80 từ), 2-4 câu.
- Vào thẳng vấn đề người đọc đang gặp hoặc trả lời ngay câu hỏi chính. Không giới thiệu chung về đèn LED, không giới thiệu công ty, không mở bằng định nghĩa sách giáo khoa nếu người tìm không hỏi định nghĩa.
- Mở bằng một trong hai cách (01/12/2026): câu hỏi nhu cầu của người đọc, hoặc câu trả lời ngắn cho từ khóa. Có ít nhất một thông tin cụ thể (con số, tiêu chuẩn, vật liệu, nơi ứng dụng). Câu cuối nói bài giúp người đọc được gì bằng nội dung cụ thể ("... cách chọn công suất theo chiều cao lắp"), không dùng câu mẫu "Bài viết dưới đây sẽ giúp bạn" (Knowledge 8.4).

### 2.2 Đoạn trả lời nhanh, ví dụ tính toán
- Đoạn trả lời nhanh (Knowledge 8.1) đặt ngay sau sapo, hoặc gộp với sapo khi sapo đã trả lời thẳng câu hỏi chính.
- Ví dụ tính toán theo Knowledge 8.2 (MF theo môi trường, làm tròn số đèn lên).

### 2.3 Kết bài và FAQ
- Kết bài theo file 1 mục 7.2. Kết bài đặt ngay sau H2 nội dung cuối, trước FAQ. **FAQ là H2 cuối của bài** (07/12/2026).
- CTA nhẹ ("Liên hệ HLB qua hotline 0967569588 để được tư vấn ..." kèm lợi ích: báo giá theo số lượng, tính số đèn bằng DIALux, đèn mẫu cho dự án), có thể dẫn sang trang danh mục liên quan.

## 3. Chuẩn SEO on-page

Áp dụng đầy đủ Knowledge mục 9 (từ khóa, heading, link, SEO title, meta, slug, ảnh, FAQ, schema) và CTA theo Knowledge 8.6. H1, SEO title ngoài 55-65 ký tự thì `kiem_tra_bai.py` báo LỖI.

## 4. Đầu ra

Trả bài theo 3 phần: **A. Thông tin SEO**, **B. Nội dung bài viết** (Markdown), **C. Ghi chú cho người duyệt**. Yêu cầu chi tiết ở Knowledge mục 10. Đăng bản nháp là việc của trưởng phòng: `quy_trinh/dang_ban_nhap.md`.

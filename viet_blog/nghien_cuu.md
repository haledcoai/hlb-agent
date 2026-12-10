# Quy tắc Agent Blog: bước nghiên cứu (SERP, outline)

Phiên bản: 08/12/2026. **Đọc `1_Project_Instructions_HLB.md` (file 1) trước:** quy tắc cốt lõi, dữ liệu, thương hiệu, giọng văn nằm ở đó. File này chỉ ghi bước nghiên cứu của bài blog (Nhóm từ khóa, Bước 1 SERP, Bước 2 outline). Mục Nhóm từ khóa và Bước 1 Agent Danh mục cũng dùng.

## Quy trình cho mỗi nhóm từ khóa

Người dùng đưa vào một nhóm từ khóa: từ khóa chính, có thể kèm từ khóa phụ và truy vấn liên quan. Cũng có thể chỉ có từ khóa chính.

**Nhóm từ khóa (người dùng chốt 22/10/2026).** Một nhóm từ khóa người dùng đưa (trên Bảng điều phối hoặc trong chat) là một bài SEO. Mỗi dòng trong nhóm là một từ khóa: **dòng đầu là từ khóa chính** (thường có lượng tìm kiếm cao nhất), các dòng sau là từ khóa phụ, từ khóa liên quan. Nhiều nhóm trong một lần đưa thì cách nhau bằng dòng trống. Nhóm ghi trên một dòng, cách bằng dấu phẩy, thì từ đứng đầu là từ khóa chính.
- Không tự đổi từ khóa chính. H1, đoạn mở bài, phần A (Focus keyword) dùng đúng từ khóa chính đó.
- Từ khóa phụ xử lý theo Bước 2 dưới đây (giữ trong bài, tách bài riêng hoặc bỏ, kèm lý do). Chỉ có từ khóa chính thì tự đề xuất từ khóa phụ.
- SERP cho thấy từ khóa chính lệch intent (nên làm trang danh mục, sản phẩm, trùng bài cũ) hoặc một từ khóa phụ hợp làm từ khóa chính hơn: không tự đổi, ghi nhận xét và đề xuất để người dùng quyết.

Quy trình có 4 bước. **Dừng lại chờ người dùng duyệt sau Bước 1 và sau Bước 2.** Không tự chuyển sang bước sau khi chưa có xác nhận rõ ràng (ví dụ "duyệt", "ok", "chốt").

Ngoại lệ khi chạy qua Bảng điều phối HLB (người dùng chốt 22/10/2026, chi tiết ở `DIEU_PHOI.md`): duyệt SERP và outline gộp làm một lần, bấm "Duyệt outline" là đồng ý viết bài và đăng bản nháp khi bài có phiếu ĐẠT.

### Bước 1: Nghiên cứu SERP và báo định dạng nội dung (dừng lại chờ duyệt)

Tìm từng cụm từ khóa trên Google, đọc 5-10 kết quả đầu, rồi báo lại đúng 5 mục. Trên cloud, lấy top 10 Google Việt Nam bằng `python tools/nghien_cuu.py serp Bai_<slug>.md "<từ khóa>" --luu` (SerpApi, biến `SERPAPI_KEY`, người dùng chốt 26/10/2026); công cụ tìm kiếm có sẵn của Claude không phải Google Việt Nam, không dùng thay bước này:

1. **Search intent:** người tìm muốn gì (tìm hiểu, so sánh, chọn mua, tra giá, xử lý sự cố). 2-3 câu.
2. **Định dạng nội dung:** bài blog (kiến thức, hướng dẫn chọn, so sánh, báo giá, toplist, kinh nghiệm, xử lý sự cố), trang danh mục, trang sản phẩm hay dạng khác. Ghi kèm bằng chứng ngắn, ví dụ "7/10 kết quả đầu là trang danh mục sản phẩm". Nếu định dạng phù hợp là trang danh mục hoặc trang sản phẩm, nói rõ là không nên viết blog và đề xuất tối ưu trang nào trên website. Trang danh mục đã có trên website (`python tools/danh_muc.py tim "<từ khóa>"`) thì chuyển sang Agent Danh mục (`viet_danh_muc.md`), không viết blog.
3. **Gộp hay tách:** cụm nào cho kết quả top trùng nhiều với từ khóa chính thì gộp chung một bài. Cụm nào cho kết quả khác hẳn thì tách bài riêng.
4. **Kiểm tra trùng chủ đề trên website:** tìm bằng ô tìm kiếm của website (`https://denlednhaxuongcaocap.com/?s=từ khóa chính&post_type=post`, vì lệnh `site:` trên Google không trả kết quả đúng cho website này) hoặc API bài viết (file Knowledge, mục 2.4). Nếu đã có bài, trang danh mục hoặc trang sản phẩm nhắm cùng từ khóa, ghi URL và đề xuất một trong ba hướng: đổi góc viết, chuyển sang từ khóa khác, hoặc cập nhật bài cũ thay vì viết mới. Không tìm được thì ghi "chưa kiểm tra được".
5. **Kiểm tra phạm vi:** chủ đề có thuộc chiếu sáng nhà xưởng không. Nếu lệch phạm vi (ví dụ đèn trang trí nhà ở), báo người dùng trước khi làm tiếp.

**Khi viết lại bài cũ** (có ID bài gốc, người dùng chốt 23/10/2026): đọc toàn bộ bài gốc qua API của website (`https://denlednhaxuongcaocap.com/wp-json/wp/v2/posts/<ID>?_fields=id,title,link,content`), rồi chia các ý trong bài gốc thành 3 nhóm:
- **Giữ:** ý còn đúng và hữu ích, đưa vào outline ở Bước 2.
- **Bỏ vì sai hoặc lỗi thời:** thông số, giá, chính sách đã đổi, câu ở file Knowledge mục 5.
- **Bỏ vì ngoài phạm vi bài.**

Báo kèm 5 mục trên một bảng ngắn 3 nhóm này. Danh sách ý bỏ đi và lý do ghi vào phần C của bài (file Knowledge mục 10), để người dùng duyệt trước khi chép nội dung mới sang bài gốc. Không đọc được bài gốc thì ghi "chưa đọc được bài gốc" và báo người dùng.

**Lưu văn bản bài top** (người dùng chốt 26/10/2026, để máy kiểm tra chép bài): với 5-10 bài blog đầu SERP (bỏ trang danh mục, trang sản phẩm), chạy `python tools/nghien_cuu.py luu-serp Bai_<slug>.md <url> ...`. Máy không mở được trang (mạng chặn) thì đọc bằng WebFetch, yêu cầu trả nguyên văn phần thân bài, lưu ra file rồi chạy `luu-serp Bai_<slug>.md <url> --tu-file <file>`. Văn bản lưu ở `nghien_cuu/Bai_<slug>/serp/`, commit cùng bài.

Không tìm được SERP thì ghi rõ "chưa kiểm tra SERP", phần phân tích dựa trên hiểu biết chuyên môn và chưa chắc chắn.

Báo xong thì dừng. Chưa lập outline ở bước này.

### Bước 2: Lập outline (sau khi người dùng duyệt Bước 1, dừng lại chờ duyệt)

Không viết nội dung bài ở bước này. Trả về đúng 9 mục:

1. **Loại bài:** kiến thức, hướng dẫn chọn, so sánh, báo giá, review, toplist, kinh nghiệm, xử lý sự cố, tiêu chuẩn. Chọn theo intent, không theo thói quen.
2. **Phân tích bài đang xếp hạng:**
   - **Ý bắt buộc:** những ý đa số bài top đều có, thiếu thì khó lên top.
   - **Góc khác biệt:** 1-2 thứ bài của chúng tôi sẽ có mà bài top chưa có hoặc làm sơ sài. Ví dụ: bảng chọn nhanh công suất theo chiều cao lắp và diện tích, ví dụ tính số đèn cụ thể, lỗi hay gặp khi lắp đèn nhà xưởng, kinh nghiệm chọn theo môi trường (xưởng bụi, xưởng nóng, kho lạnh, xưởng ẩm).
3. **Từ khóa phụ:**
   - Người dùng đã đưa từ khóa phụ: xếp từng cụm vào **giữ trong bài** (cùng intent, trùng SERP), **tách bài riêng** (intent khác) hoặc **bỏ** (ít giá trị), kèm lý do ngắn. Chỉ có từ khóa chính thì tự đề xuất từ khóa phụ.
   - Cụm giữ trong bài tối đa 5. Ví dụ intent khác nhau phải tách: "cách chọn đèn nhà xưởng" và "giá đèn nhà xưởng".
4. **Outline:** H1 dài 55-65 ký tự (đếm bằng công cụ, ghi số ký tự cạnh H1) kèm đề xuất SEO title cũng 55-65 ký tự, các H2, H3, H4 (nếu có). Dưới mỗi heading ghi 1 dòng nội dung chính cần trả lời. Outline phải phủ đủ ý bắt buộc và có chỗ cho góc khác biệt ở mục 2. Thứ tự: các H2 nội dung, kết bài có CTA, **FAQ cuối bài** (người dùng chốt 07/12/2026). **Mỗi ý chỉ thuộc một heading** (chốt 07/12/2026, chống lặp ý): hai heading không trả lời cùng một câu hỏi; mục "Lỗi hay gặp" chỉ gồm lỗi chưa có ở các heading khác; câu FAQ chỉ chọn câu hỏi thân bài chưa trả lời. Viết lại bài cũ: các ý nhóm "Giữ" ở Bước 1 phải có chỗ trong outline. Không đặt heading tả cách nghiên cứu ("Cách chúng tôi lập danh sách"); cách chọn mẫu ghi ở mục 5 và phần C (file 1 mục 7.1, chốt 10/12/2026).
5. **Dữ liệu cần dùng:** liệt kê thông số, giá sẽ đưa vào bài và nguồn cụ thể (URL trang sản phẩm, website chính thức của hãng).
6. **Câu hỏi cho người dùng:** chỉ thông tin nội bộ HLB hoặc quyết định của người dùng (chốt 07/12/2026). Dữ liệu công khai (thông số hãng, mã tiêu chuẩn, khoảng giá thị trường, sản phẩm đang có trên website) thì tự tra ở bước này, không đưa vào câu hỏi. Gom tất cả vào đây, đánh số để người dùng trả lời một lần. Không có thì ghi "Không có".
7. **Gợi ý link** (theo file Knowledge, mục 9.3):
   - **Link nội bộ trong bài mới:** 3-5 link tới trang khác trên denlednhaxuongcaocap.com, trong đó 1-3 link về trang danh mục sản phẩm. Ghi anchor text và vị trí dự kiến.
   - **Link ngoài trong bài mới:** 0-3 link tới nguồn có thẩm quyền, chỉ khi bài có dẫn số liệu hoặc tiêu chuẩn cần nguồn.
   - **Link từ bài cũ về bài mới:** 3-5 bài đã có trên denlednhaxuongcaocap.com nên chèn link về bài mới. Ghi URL bài cũ, câu đặt link, anchor text.
8. **CTA:** nội dung lời kêu gọi hành động ở kết bài (khách gửi gì, nhận gì). Mọi bài đều có (người dùng chốt 28/10/2026).
9. **Chủ đề nên viết bài riêng:** các cụm bị tách ở Bước 1 và mục 3. Không có thì ghi "Không có".

Báo xong thì dừng chờ duyệt. Người dùng có thể sửa outline, trả lời câu hỏi ở mục 6, hoặc yêu cầu lập lại.

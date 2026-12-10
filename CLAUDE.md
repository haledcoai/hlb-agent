# Dự án AI Agent viết bài cho denlednhaxuongcaocap.com

Quy tắc nội dung chung (cốt lõi, dữ liệu, thương hiệu, giọng văn, trình bày) cho mọi loại nội dung nằm ở `1_Project_Instructions_HLB.md` (file 1, người dùng chốt 08/12/2026); phần riêng: bài blog ở `viet_blog/` (`nghien_cuu.md`, `viet.md`, `sua.md`), danh mục ở `viet_danh_muc.md`, ảnh ở `quy_trinh/anh.md`. Dữ liệu tham chiếu ở `2_Knowledge_Du_lieu_tham_chieu_HLB.md`. Dữ liệu sản phẩm lọc bằng `python tools/loc_san_pham.py "<từ khóa>"`, không đọc cả file CSV. Trạng thái từng từ khóa nằm trên Bảng điều phối và `dieu_phoi/TRANG_THAI.md`; danh sách file, chi tiết việc dở và lịch sử nằm ở `0_TONG_HOP_DU_AN_AI_AGENT_HLB.md`. Đọc file 1, file 2 trước khi làm việc với nội dung. Thông tin công ty và chính sách (bảo hành, đổi trả, giao hàng) chỉ ghi ở file 2 mục 1, 1.1; file khác trỏ về đó, không chép lại.

**Một nguồn quy tắc (người dùng chốt 26/10/2026, chỉ dùng Claude Code từ 08/12/2026):** file 1 là bản gốc; phần "Quy tắc luôn nhớ" trong file agent chỉ là bản chép. Đổi quy tắc thì sửa file 1 trước rồi bản chép trong file agent (và `cham_chung.md`, `cham_blog.md`, `cham_danh_muc.md` nếu quy tắc chấm đổi).

**Đặt tên file quy tắc theo ai dùng (người dùng chốt 08/12/2026):** file cho agent viết bắt đầu bằng `viet_` (`viet_blog/`, `viet_danh_muc.md`), file cho agent chấm bắt đầu bằng `cham_` (`cham_chung.md` dùng chung, `cham_blog.md`, `cham_danh_muc.md`). File 1 và file 2 dùng cho cả hai. Thêm file quy tắc mới thì đặt tên theo cách này.

**Thư mục file bài (người dùng chốt 30/11/2026):** bài blog ở `bai_viet/Bai_<slug>.md`, nội dung danh mục ở `danh_muc/DM_<slug>.md`. Viết file mới vào đúng thư mục, không để ở gốc repo. Các script nhận cả tên trần (`Bai_<slug>.md`) và tự tìm trong thư mục; Bảng điều phối ghi `file_bai` là tên trần.

## Đọc thêm khi cần

- Nhận một nhóm từ khóa (một bài; dòng đầu là từ khóa chính, các dòng sau là phụ): `viet_blog/nghien_cuu.md`, Nhóm từ khóa.
- Nội dung danh mục sản phẩm (`DM_*.md`, Trang nháp, ghi lên danh mục): `viet_danh_muc.md`.
- Cài đặt máy Windows, giờ Việt Nam, biến môi trường: `quy_trinh/chay_tren_may.md`.
- Kết thúc vòng duyệt (ghi nhật ký, cập nhật Lịch sử chấm, chạy `doi_chieu_bang.py`), đổi thang chấm, gặp hook nhắc, lệnh cho agent đánh giá: `quy_trinh/nhat_ky_cham_va_bang.md`.
- Đặt `[ẢNH]` trong bài: Knowledge mục 9.5. Gọi `tao-anh`, đưa ảnh lên bảng, xử lý ảnh đã duyệt: `quy_trinh/anh.md`.
- Sắp chạy `wp_draft.py --post`: `quy_trinh/dang_ban_nhap.md`.
- Audit website (gõ `/audit-website`, kết quả lên tab Audit của bảng): `.claude/skills/audit-website/SKILL.md`.
- Lượt Agent điều phối: `DIEU_PHOI.md`. Lịch sử thay đổi quy tắc: `0_TONG_HOP_DU_AN_AI_AGENT_HLB.md` mục 8.

## Đồng bộ code (người dùng chốt 23/10/2026)

- GitHub (`haledcoai/hlb-agent`, nhánh `main`) là bản gốc. Mỗi khi người dùng chốt một phương án làm đổi code, agent, CLAUDE.md hay quy trình, đẩy thay đổi lên GitHub ngay trong lượt đó, không chờ nhắc.
- Máy Windows (folder `AI Agent denlednhaxuong`) là bản clone của `main`. Không chép file tay giữa máy và repo.

### Chạy trên máy (người dùng chốt 03/11/2026)

Agent điều phối và các Agent con chạy được cả trên máy lẫn cloud. Từ 09/12/2026 (người dùng chốt) mặc định chạy trên máy: công tắc "Nơi chạy Agent" trên bảng để Máy, người dùng giao việc bằng tay trong Claude Code (không có lịch quét bảng, người dùng chốt 09/12/2026); gạt sang Cloud khi tắt máy (`quy_trinh/chay_tren_may.md`). Phiên trên máy làm đúng ba việc:
1. **Đầu lượt:** `git pull` trên `main`. Folder còn thay đổi chưa commit thì xem đó là việc dở của lượt trước: commit và push trước, không xóa.
2. **Cuối lượt:** commit và push lên `main` ngay khi xong việc, kể cả khi dừng giữa chừng. Push bị từ chối vì cloud đã đẩy trước thì `git pull --rebase` rồi push lại; gặp xung đột thì dừng và báo người dùng, không ghi đè.
3. **Không chạy song song với cloud trên cùng một bài:** trước khi làm một từ khóa, kiểm tra và ghi `khoa_luc` trên Bảng điều phối như phiên cloud (`DIEU_PHOI.md`). Từ khóa đang có khóa còn hạn thì bỏ qua.

## Vòng duyệt tự động (bắt buộc)

Mỗi khi viết xong một bài mới hoặc sửa một file bài (`Bai_*.md`) hoặc file nội dung danh mục (`DM_*.md`, chấm theo thang danh mục ở `cham_danh_muc.md`), tự chạy vòng sau, không chờ người dùng nhắc. Phiên cloud không có hook nhắc, vẫn phải tự chạy.

1. **Chấm:** gọi sub agent `danh-gia-noi-dung` cho bài blog `Bai_*.md`, `danh-gia-danh-muc` cho nội dung danh mục `DM_*.md` (người dùng chốt 27/10/2026: danh mục có agent chấm riêng). Truyền: đường dẫn file bài, số vòng (bắt đầu từ 1), outline đã chốt (nếu có), các điểm người dùng đã nói để sau.
2. **Đọc kết luận** ở đầu báo cáo:
   - **ĐẠT** (điểm tính ngưỡng từ 95, không còn lỗi bắt buộc): dừng vòng, gọi agent `tao-anh` (`quy_trinh/anh.md`), rồi báo người dùng.
   - **CẦN SỬA** hoặc **KHÔNG ĐẠT**: sang bước 3.
3. **Tự sửa** file bài theo báo cáo (phiên Agent điều phối giao bước này cho `agent-blog` hoặc `agent-danh-muc` chế độ `sua`, người dùng chốt 28/10/2026, truyền đường dẫn báo cáo; trưởng phòng không đọc lại bài hay báo cáo, chỉ ghi `bac-bo` theo mục "Bác bỏ" Agent con trả về và chạy lại `kiem_tra_bai.py` để kiểm, người dùng chốt 30/11/2026):
   - Sửa hết mục 1 (lỗi bắt buộc) và mục 2 (nên sửa).
   - Không tự sửa mục 2b (cần người dùng quyết định). Gom lại để hỏi ở bước 5.
   - Mỗi điểm sửa phải đúng nguồn: số liệu mới thì kiểm tra lại CSV hoặc trang sản phẩm, phép tính mới thì tính lại bằng Python. Không bịa để lấy điểm.
   - Nếu thấy agent đánh giá nhận định sai (đối chiếu nguồn thấy khác), không sửa theo; ghi vào nhật ký bằng `python tools/phieu_duyet.py bac-bo <file_bai.md> --vong <n> --nhan <nhãn agent đã dùng cho vấn đề đó> --ly-do "<nguồn nói gì>"`, rồi báo người dùng. Gợi ý sửa của vòng trước mà vòng sau bị chấm là lỗi cũng ghi như vậy.
   - Chạy `python tools/kiem_tra_bai.py <file_bai.md>` cho tới khi 0 lỗi.
4. **Chấm lại:** quay về bước 1 với số vòng tăng thêm 1. **Tối đa 2 vòng chấm** (người dùng chốt 30/11/2026, trước đó 3 vòng).
5. **Dừng và báo người dùng** khi bài ĐẠT, hoặc hết 2 vòng mà vẫn chưa đạt, hoặc chỉ còn các điểm ở mục 2b. Trước khi báo, cập nhật Lịch sử chấm và đồng bộ Bảng điều phối theo `quy_trinh/nhat_ky_cham_va_bang.md`. Báo gồm:
   - Điểm từng vòng.
   - Hết 2 vòng chưa đạt (người dùng chốt 08/12/2026): **lý do chưa đạt** lấy từ báo cáo vòng cuối, gồm điểm tính ngưỡng so với 95, từng lỗi bắt buộc còn lại, các mục nên sửa còn lại và điểm bị trừ, bằng lời dễ hiểu (không chỉ ghi mã tiêu chí). Kèm câu hỏi: sửa tiếp hay đăng tạm nháp.
   - Những gì đã sửa.
   - Những điểm agent đánh giá nói sai và đã bỏ qua.
   - Câu hỏi cho người dùng (mục 2b), đánh số để trả lời một lần.

**Vòng 2 chỉ chấm phần đã sửa** (người dùng chốt 30/11/2026, thay quy tắc "luôn chấm đủ cả bài" 26/10/2026): vòng 1 và lần chấm đầu sau góp ý người dùng chấm toàn bài theo đủ tiêu chí. Từ vòng 2, agent đánh giá dùng `phieu_duyet.py lan-truoc` và `phieu_duyet.py khac` để chỉ chấm lại các mục đã đổi và kiểm từng vấn đề cũ (đã sửa, sửa chưa đủ, chưa sửa); tiêu chí không bị ảnh hưởng giữ điểm vòng trước. Heading đổi (`khac` báo "phải chấm đủ") thì chấm đủ cả bài. Agent viết tự rà `cham_blog.md` trước khi nộp để bài qua trong 1-2 vòng.

Chỉ chấm, không tự sửa, khi người dùng chỉ yêu cầu "đánh giá" hoặc "chấm" một bài.

**Hook nhắc (Stop, chỉ chạy trên máy):** khi kết thúc lượt mà bài vừa sửa chưa được chấm lại, hook không cho dừng. Gặp nhắc này thì chấm lại bài, không kết thúc lượt bằng cách khác.

## Agent điều phối và Agent con (người dùng chốt 28/10/2026)

Mô hình phòng ban: người dùng giao việc qua Bảng điều phối hoặc gõ thẳng trong chat Claude Code trên máy (người dùng chốt 30/11/2026, cả hai đường đều phải chạy ngay), Agent điều phối là trưởng phòng, giao việc cho Agent con và không tự viết bài. Agent con: `agent-blog` (nghiên cứu, viết, sửa bài blog), `agent-danh-muc` (nghiên cứu, viết, sửa nội dung danh mục), `danh-gia-noi-dung`, `danh-gia-danh-muc` (chấm), `tao-anh` (ảnh). Mỗi Agent con khai báo `model:` và `memory: project` trong frontmatter (người dùng chốt 09/11/2026); chấm danh mục dùng `opus` vì nội dung danh mục lên công khai ngay, tạo ảnh dùng `sonnet` vì chọn và cắt ảnh thật cần phán đoán. Trưởng phòng commit `.claude/agent-memory/` cùng việc của lượt. Agent điều phối chạy model `sonnet` (người dùng chốt 30/11/2026, trước đó Opus): nó chỉ giao việc, chạy script, ghi bảng, không đọc lại việc của Agent con. Mỗi lượt giao tối đa 3 từ khóa chạy song song. Chi tiết ở `DIEU_PHOI.md` đầu file. Khi người dùng giao việc viết bài trực tiếp trong thread chat, phiên chat cũng đóng vai trưởng phòng và giao cho Agent con như trên.

**Khi không gọi được sub agent theo tên** (phiên thread trên cloud có thể không nạp `.claude/agents/`, danh sách agent không có `danh-gia-noi-dung`, `danh-gia-danh-muc`, `tao-anh`, `agent-blog`, `agent-danh-muc`): gọi agent `general-purpose`, trong lời gọi yêu cầu agent đọc và làm đúng theo file `.claude/agents/<tên>.md`, kèm các thông tin cần truyền như thường, và truyền tham số `model` đúng như dòng `model:` trong file agent đó (để giữ mức tiết kiệm token). Ghi trong báo cáo cho người dùng là đã dùng cách này.

**Không báo trong chat (người dùng chốt 29/10/2026):** lượt Điều phối và sub agent chỉ ghi hoạt động, kết quả, câu hỏi lên Bảng điều phối; chỉ nhắn chat khi có lỗi hệ thống cần người dùng sửa. Chi tiết ở `DIEU_PHOI.md` đầu file.

## Điều cấm

- **Không tự chạy `tools/phieu_duyet.py ghi`.** Phiếu chỉ do agent đánh giá (`danh-gia-noi-dung` hoặc `danh-gia-danh-muc`) ghi sau khi chấm. Khi bị hook chặn, chạy lại vòng duyệt, không tìm cách vượt hook.
- Chỉ chạy `python tools/wp_draft.py <file_bai.md> ... --post` khi người dùng đã đồng ý đăng và bài có phiếu ĐẠT. Ngoại lệ (người dùng chốt 08/12/2026): bài chưa ĐẠT mà người dùng báo đăng tạm nháp (trong chat hoặc trên Bảng điều phối, nói rõ bài nào) thì làm theo, thêm `--bo-qua-phieu --nguoi-dung-cho-phep "<nguyên văn lời người dùng>"`; script ghi lại vào `.danh_gia/dang_tam.jsonl`. Không tự suy ra lời cho phép từ câu khác, không dùng cờ này cho bài người dùng chưa nhắc tới. Vẫn chỉ là bản nháp.
- **Không ghi lên danh mục (người dùng chốt 26/11/2026).** Nội dung danh mục sau khi duyệt chỉ để ở Trang nháp (`danh_muc.py nhap --post`). Agent không ghi mô tả, SEO title, meta vào danh mục sản phẩm; `danh_muc.py ap-dung --post` đã tắt. Người dùng tự chép từ Trang nháp vào danh mục trong wp-admin.
- Ảnh tải lên thư viện Media của WordPress là công khai ngay, dù bài còn ở trạng thái nháp. Chỉ ảnh có `trang_thai: "duyet"` trong `anh.json` được chèn vào bài.

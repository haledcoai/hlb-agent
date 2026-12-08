# Đăng bản nháp bài blog

Đọc khi sắp chạy `tools/wp_draft.py ... --post`. Các điều cấm (khi nào được `--post`, ai được ghi phiếu, cờ bỏ qua phiếu) chỉ ghi ở `CLAUDE.md` mục Điều cấm; cách đặt tiêu đề, slug bản nháp ở mục cuối file này.

- `wp_draft.py --post` và hook (khi có) chặn lệnh đăng nếu thiếu phiếu ĐẠT, phiếu không khớp nội dung hiện tại (bài bị sửa sau lần chấm), hoặc `kiem_tra_bai.py` còn lỗi. Kiểm tra trước bằng `python tools/phieu_duyet.py xem <file_bai.md>`.
- Lệnh đăng cũng bị chặn khi phần B còn quá 5 chỗ `[CẦN BỔ SUNG]` (người dùng chốt 26/10/2026): gửi người dùng danh sách dữ liệu cần bổ sung thay vì đăng.
- `wp_draft.py --post` tự kiểm tra phiếu như hook (phiên cloud không nạp hook).
- **Đăng tạm nháp bài chưa ĐẠT (người dùng chốt 08/12/2026):** hết 2 vòng chưa đạt thì báo người dùng lý do chưa đạt (CLAUDE.md bước 5). Người dùng báo đăng tạm thì chạy `--post --bo-qua-phieu --nguoi-dung-cho-phep "<nguyên văn lời người dùng>"`; script in lý do chưa đạt và ghi `.danh_gia/dang_tam.jsonl`. Báo lại người dùng ID nháp và các điểm còn chưa đạt.
- **Bản nháp chỉ có nội dung bài (người dùng chốt 08/12/2026):** `wp_draft.py` không chèn khối "GHI CHÚ BIÊN TẬP" (loại bài, bảng SEO, phần C), chỗ `[ẢNH]` còn thiếu, hay dòng "Ghi chú" dưới ảnh. SEO title, meta, focus keyword vẫn điền vào Rank Math; phần C xem ở file bài và Bảng điều phối. Tiêu đề nháp vẫn có tiền tố `[MỚI]` hoặc `[CẬP NHẬT #id]` để biết cách đăng.
- **Lưu ý đề xuất trước khi lên nháp (người dùng chốt 08/12/2026):** chạy xem trước, `wp_draft.py` in mục "LƯU Ý CHO NGƯỜI DÙNG" (ảnh thiếu, placeholder còn trong phần B, lưu ý về từng ảnh, ảnh chưa đối chiếu ngữ cảnh). Trưởng phòng đưa danh sách này lên Bảng điều phối (câu hỏi của từ khóa) hoặc báo trong chat, kèm đề xuất xử lý, trước khi `--post`; không ghi vào bản nháp.
- Bản nháp xuất dạng khối Gutenberg (đoạn, heading, danh sách, bảng, ảnh là khối Image căn giữa có chú thích), mở trong trình soạn thảo là các khối riêng. Nháp tạo trước 08/12/2026 còn khối ghi chú cũ thì ghi đè bằng `--draft-id` khi người dùng đồng ý.

## Lệnh đăng theo loại bài (chuyển từ file 1 cũ mục 10, 08/12/2026)

Trưởng phòng đăng sau khi bài có phiếu ĐẠT:
- Bài viết lại bài đã có (Bước 1 đề xuất cập nhật bài cũ): đăng với `--update <ID bài gốc>`. Bản nháp có tiêu đề `[CẬP NHẬT #ID] ...`, slug `ban-nhap-cap-nhat-ID`, không bao giờ ghi đè bài gốc.
- Bài đã có bản nháp: thêm `--draft-id <ID bản nháp>` để ghi đè đúng bản nháp đó (nội dung, excerpt, Rank Math), không tạo bản nháp mới.
- Chủ đề mới: đăng với `--new`. Bản nháp có tiêu đề `[MỚI] ...`.
- Trước khi đăng: vòng duyệt tự động trong `CLAUDE.md` (chấm, ĐẠT từ 95, tối đa 2 vòng). Không gọi được agent chấm theo tên thì gọi `general-purpose` chấm thay (CLAUDE.md), không bỏ bước chấm.
- Luôn chạy xem trước (không có `--post`) rồi mới gửi. Chỉ gửi khi người dùng đã đồng ý đăng (bấm "Duyệt outline" trên Bảng điều phối hoặc nói trong chat) và bài có phiếu ĐẠT.
- Báo người dùng ID bản nháp và link mở trong wp-admin.

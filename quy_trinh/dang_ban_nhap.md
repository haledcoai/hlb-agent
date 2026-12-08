# Đăng bản nháp bài blog

Đọc khi sắp chạy `tools/wp_draft.py ... --post`. Các điều cấm (khi nào được `--post`, ai được ghi phiếu, cờ bỏ qua phiếu) chỉ ghi ở `CLAUDE.md` mục Điều cấm; cách đặt tiêu đề, slug bản nháp ở `1_Project_Instructions_Auto_Blog_HLB.md` mục 10.

- `wp_draft.py --post` và hook (khi có) chặn lệnh đăng nếu thiếu phiếu ĐẠT, phiếu không khớp nội dung hiện tại (bài bị sửa sau lần chấm), hoặc `kiem_tra_bai.py` còn lỗi. Kiểm tra trước bằng `python tools/phieu_duyet.py xem <file_bai.md>`.
- Lệnh đăng cũng bị chặn khi phần B còn quá 5 chỗ `[CẦN BỔ SUNG]` (người dùng chốt 26/10/2026): gửi người dùng danh sách dữ liệu cần bổ sung thay vì đăng.
- `wp_draft.py --post` tự kiểm tra phiếu như hook (phiên cloud không nạp hook). Cờ bỏ qua phiếu chỉ người dùng tự dùng (`CLAUDE.md` mục Điều cấm).
- **Bản nháp chỉ có nội dung bài (người dùng chốt 08/12/2026):** `wp_draft.py` không còn chèn khối "GHI CHÚ BIÊN TẬP" (loại bài, bảng SEO, phần C) ở đầu bản nháp, không chèn chỗ `[ẢNH]` còn thiếu. SEO title, meta, focus keyword vẫn điền vào Rank Math; phần C xem ở file bài và Bảng điều phối. Tiêu đề nháp vẫn có tiền tố `[MỚI]` hoặc `[CẬP NHẬT #id]` để biết cách đăng.

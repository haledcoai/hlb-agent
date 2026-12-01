# Điều phối: hoàn thiện ảnh và ảnh làm lại

Đọc khi có từ khóa `cho_hoan_thien`, ảnh `lam_lai` hoặc yêu cầu ảnh `moi` (collection `anh`, `yeu_cau`). Cách làm ảnh chi tiết: `quy_trinh/anh.md`.

## `cho_hoan_thien` (người dùng bấm "Đã duyệt ảnh xong")

Đổi sang `dang_hoan_thien`. Đọc collection `anh`, `yeu_cau` trên bảng, xử lý như "xử lý ảnh đã duyệt" (`quy_trinh/anh.md`).
- Ảnh `loai_bo` (người dùng bấm "Loại bỏ ảnh"): chép về `anh.json`, không tạo ảnh thay thế, không sửa file bài, nháp tự bỏ chỗ ảnh đó (`quy_trinh/anh.md`, mục "Ảnh người dùng loại bỏ").
- Còn ảnh `lam_lai` hoặc yêu cầu mới: làm lại, quay về `cho_duyet_anh`.
- Đủ ảnh duyệt: `wp_draft.py --post --draft-id <draft_id>` để chèn ảnh, kiểm tra thẻ ảnh, alt, link, Rank Math, rồi chuyển `san_sang_dang`. Bài danh mục: `dieu_phoi/danh_muc.md`.

## Ảnh bị yêu cầu làm lại (người dùng chốt 23/10/2026)

`list` collection `anh` và `yeu_cau`.
- Ảnh `loai_bo` không phải việc riêng: chỉ chép về `anh.json` khi bài tới lượt hoàn thiện, không gọi `tao-anh`.
- Ảnh `lam_lai` hoặc yêu cầu `moi` thì làm ngay trong lượt này, dù từ khóa đang ở `cho_duyet_anh` hay trạng thái nào (trừ khi từ khóa đang tạm dừng), không chờ người dùng bấm "Đã duyệt ảnh xong". Gọi `tao-anh` cho đúng ảnh đó kèm `ghi_chu` của người dùng, rồi đưa lên bảng như `quy_trinh/anh.md` mục "Đưa ảnh lên trang" (ảnh làm lại). Nút "Làm lại" trên bảng gọi Agent chạy ngay; gọi không được thì người dùng bấm "Gọi lại Agent".

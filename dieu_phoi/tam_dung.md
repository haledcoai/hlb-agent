# Điều phối: tạm dừng và tiếp tục

Đọc khi ở điểm kiểm tra (`DIEU_PHOI.md` mục 3b) gặp `dang_dung`, `cau_hinh/chung.tam_dung_tat_ca` bật giữa lượt, từ khóa đang làm không còn trên bảng, `dang_dung` quá 1 giờ, hoặc từ khóa vừa được bấm Tiếp tục. Người dùng chốt 27/10/2026.

Chỉ áp dụng cho từng bài. Bài khác và từ khóa mới vẫn chạy bình thường theo giới hạn `DIEU_PHOI.md` mục 4 bước 5; bài đang dừng không giữ suất.

## Khi đang chạy

- Gặp `dang_dung`: commit và push phần đã làm, ghi `tien_do` (đã xong gì, bước kế tiếp), đổi `trang_thai: "tam_dung"`, `truoc_khi_dung` là trạng thái chờ tương ứng (`dang_nghien_cuu` về `sua_outline` nếu đã có outline, không thì `moi`; `dang_viet` về `sua_bai` nếu có góp ý, không thì `cho_viet`; `dang_tao_anh` về `cho_tao_anh`; `dang_hoan_thien` về `cho_hoan_thien`), xóa `khoa_luc`, thêm `lich_su` "Đã dừng theo yêu cầu, làm tiếp từ <tien_do>". Rồi sang từ khóa khác.
- Đang đẩy bản nháp WordPress (`wp_draft.py --post` đã chạy): làm xong bước 2 `DIEU_PHOI.md` mục 3a (kiểm tra REST) rồi mới dừng, để nháp không thiếu ảnh hay nửa bài.
- Từ khóa không còn trên bảng (người dùng đã xóa): dừng ngay, không ghi lại dòng nào lên bảng, không tạo lại `bai_viet`, `anh`.
- `cau_hinh/chung.tam_dung_tat_ca` bật: lưu phần đã làm như trên nhưng trả từ khóa về trạng thái chờ tương ứng (không đặt `tam_dung`), xóa `khoa_luc`, kết thúc lượt.
- `dang_dung` quá 1 giờ (`khoa_luc`, không có thì `cap_nhat`): lượt trước bị ngắt trước khi xác nhận. Chuyển `tam_dung` như trên (`doi_chieu_bang.py` báo việc này).

## Tiếp tục

Bảng đưa từ khóa về `truoc_khi_dung` (trạng thái chờ, không bao giờ là `dang_*`) và gọi Agent nếu đó là chặng của Agent. Agent làm tiếp theo `DIEU_PHOI.md` mục 4 bước 2, dùng lại file đã lưu trên repo (SERP, bài dở, ảnh), không làm lại từ đầu. Bài vừa bấm Tiếp tục vào lại hàng chờ như bài khác, không chen ngang bài đang chạy.

## Tạm dừng toàn bộ

`cau_hinh/chung.tam_dung_tat_ca` tách riêng khỏi dừng từng bài. Tắt đi thì bài nào người dùng đã dừng riêng vẫn dừng. Đầu lượt gặp cờ này: `DIEU_PHOI.md` mục 4 bước 0.

# Điều phối: lỗi khi đẩy bản nháp WordPress

Đọc khi bước 1 hoặc 2 của `DIEU_PHOI.md` mục 3a lỗi (mạng, đăng nhập, quyền chạy lệnh bị chặn), hoặc khi gặp từ khóa `cho_duyet_bai` không có `nhap_khop`.

- Vẫn làm bước 3, 4 mục 3a để người dùng đọc được bài, nhưng không ghi `nhap_khop` và ghi rõ trong `cau_hoi` dòng đầu: "Bản nháp WP chưa cập nhật: <lý do>".
- Lượt chạy sau thấy từ khóa `cho_duyet_bai` không có `nhap_khop` mà phiếu vẫn ĐẠT và khớp file thì thử đẩy lại (việc ngắn, không tính vào giới hạn).
- Lỗi không tự xử lý được: `DIEU_PHOI.md` mục 4 bước 6. Đầu lượt thiếu mật khẩu hoặc không vào được website thì chỉ làm việc không cần đăng (mục 4 bước 1b).
- Hướng dẫn tạo Application Password: `tools/HUONG_DAN_DANG_NHAP.md`. Thủ tục đăng nháp: `quy_trinh/dang_ban_nhap.md`.

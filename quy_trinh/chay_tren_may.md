# Chạy trên máy Windows (người dùng chốt 03/11/2026)

Đọc khi phiên chạy trên máy người dùng (folder `AI Agent denlednhaxuong`) và cần cài đặt git, lấy giờ, đặt biến môi trường. Ba việc đầu lượt, cuối lượt, khóa từ khóa nằm ở `CLAUDE.md` mục Đồng bộ code.

Repo trên máy đặt `git config core.autocrlf false`, để file bài giữ xuống dòng LF như cloud; không thì mã sha256 của phiếu duyệt lệch.

Giờ Việt Nam lấy bằng `TZ=UTC-7 date -Iseconds` (chạy đúng cả Git Bash trên Windows lẫn Linux; `TZ=Asia/Ho_Chi_Minh` trên Git Bash trả về giờ UTC vì thiếu dữ liệu múi giờ).

**Nơi chạy mặc định là máy (người dùng chốt 09/12/2026).** Bảng có công tắc "Nơi chạy Agent" ở đầu trang. Để "Máy của bạn" thì thao tác trên bảng chỉ ghi việc, không gọi cloud; lịch cục bộ `dieu-phoi-hlb-tren-may` của ứng dụng Claude xem bảng mỗi 15 phút (7:00-22:59) và chạy lượt điều phối trong folder này (prompt ở `dieu_phoi/prompt_lich_tren_may.md`). Lịch chỉ chạy khi máy bật và ứng dụng Claude mở. Muốn làm ngay: bấm Run now ở lịch, hoặc gõ "chạy lượt điều phối" trong Claude Code. Đi vắng, tắt máy thì gạt công tắc sang "Cloud": bảng gọi lịch cloud như trước. Lý do: phiên cloud bị chặn mạng tới phần lớn trang đối thủ khi nghiên cứu SERP và không nạp hook.

Biến môi trường (`WP_USER`, `WP_APP_PASSWORD`, `SERPAPI_KEY`) đặt làm biến môi trường người dùng của Windows (`setx TEN "giá trị"`, mở lại Claude Code sau khi đặt). Các script đọc `os.environ`, không đọc file `.env`.

Ảnh cắt từ video (`tools/anh_video.py`, chốt 30/11/2026) cần `python -m pip install -U yt-dlp imageio-ffmpeg` (imageio-ffmpeg kèm sẵn ffmpeg). Cập nhật yt-dlp khi YouTube đổi cách chặn. YouTube có thể đòi đăng nhập xác nhận không phải bot hoặc trả HTTP 429 (thường gặp trên cloud): tool báo lỗi để agent chuyển sang nền tảng khác; agent không dùng cookie hay tài khoản của người dùng.

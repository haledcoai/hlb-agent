# Chạy trên máy Windows (người dùng chốt 03/11/2026)

Đọc khi phiên chạy trên máy người dùng (folder `AI Agent denlednhaxuong`) và cần cài đặt git, lấy giờ, đặt biến môi trường. Ba việc đầu lượt, cuối lượt, khóa từ khóa nằm ở `CLAUDE.md` mục Đồng bộ code.

Repo trên máy đặt `git config core.autocrlf false`, để file bài giữ xuống dòng LF như cloud; không thì mã sha256 của phiếu duyệt lệch.

Giờ Việt Nam lấy bằng `TZ=UTC-7 date -Iseconds` (chạy đúng cả Git Bash trên Windows lẫn Linux; `TZ=Asia/Ho_Chi_Minh` trên Git Bash trả về giờ UTC vì thiếu dữ liệu múi giờ).

Nút "Chạy Agent ngay" trên bảng luôn gọi lượt chạy trên cloud, không gọi máy. Máy chỉ chạy khi người dùng mở Claude Code trong folder.

**Tạm dừng cloud (người dùng chốt 08/12/2026):** mọi việc (viết, chấm, ảnh, đẩy nháp lên denlednhaxuongcaocap.com) chạy trên máy. Hai lịch cloud `Điều phối HLB (bảng gọi)` (`trig_019cLWFmhUbwU8uuqKvz7Emw`) và `Điều phối HLB (phiên riêng)` (`trig_01BhymF1u3wo9zf4mDy4c89n`) đã tắt (`enabled: false`), nên nút "Chạy Agent ngay" không chạy lượt nào. Giao việc bằng cách gõ trong chat Claude Code trên máy; phiên máy đóng vai trưởng phòng, vẫn đọc và ghi Bảng điều phối. Muốn dùng lại cloud thì bật lại hai lịch đó (RemoteTrigger update `enabled: true`).

Biến môi trường (`WP_USER`, `WP_APP_PASSWORD`, `SERPAPI_KEY`) đặt làm biến môi trường người dùng của Windows (`setx TEN "giá trị"`, mở lại Claude Code sau khi đặt). Các script đọc `os.environ`, không đọc file `.env`.

Ảnh cắt từ video (`tools/anh_video.py`, chốt 30/11/2026) cần `python -m pip install -U yt-dlp imageio-ffmpeg` (imageio-ffmpeg kèm sẵn ffmpeg). Cập nhật yt-dlp khi YouTube đổi cách chặn. YouTube có thể đòi đăng nhập xác nhận không phải bot hoặc trả HTTP 429 (thường gặp trên cloud): tool báo lỗi để agent chuyển sang nền tảng khác; agent không dùng cookie hay tài khoản của người dùng.

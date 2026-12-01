---
name: moi-truong-video-canva
description: Lỗi môi trường hay gặp khi tạo ảnh (yt-dlp, YouTube bị proxy chặn, Canva không có trong phiên) và cách xử lý nhanh
metadata:
  type: reference
---

- `tools/anh_video.py tim` cần `yt-dlp` và `imageio-ffmpeg`. Thiếu thì cài bằng `python -m pip install -q yt-dlp imageio-ffmpeg` (đã làm 01/12/2026).
- YouTube trên phiên cloud bị proxy chặn (403 "no rule or network setting allows this host"). Không sửa được từ agent: chuyển sang TikTok.
- TikTok tìm được kết quả nhưng phần lớn là clip thương mại có logo, watermark, thợ leo thang. Facebook trả về không có kết quả cho từ khóa đèn chống nổ.
- Canva MCP (`mcp__Canva__*`) có thể không nằm trong danh sách tool của phiên. Khi đó không dùng Canva được, chuyển sang Python.
- Phiên 01/12/2026: `matplotlib` chưa có, và Pillow hệ thống (`/usr/lib/python3/dist-packages`) lỗi `_imaging`. Sửa bằng `python -m pip install -q --upgrade --force-reinstall pillow` rồi `python -m pip install -q matplotlib`. Canva MCP không có trong phiên, YouTube bị proxy chặn, TikTok ra toàn quảng cáo đối thủ có logo. Nguồn bị chặn không có nghĩa là được vẽ Python thay ảnh thật: làm theo thứ tự nguồn trong tao-anh.md, hết nguồn thì ghi "Cần người dùng làm".
- Máy Windows 01/12/2026: YouTube vào được, nhưng nh_video.py tim cho cảnh công nghiệp ngách (trạm bơm, bồn dầu, hành lang) ra toàn tin tức, người, phụ đề. chuan-hoa không phóng to ảnh dưới 800 px: ảnh hãng 600-750 px đặt lên nền trắng bằng matplotlib (xem anh/Bai_den-chong-chay-no-20w/ghep_anh_that.py). Ảnh hãng thường có watermark giữa thân (Thiên Lộc): bỏ.

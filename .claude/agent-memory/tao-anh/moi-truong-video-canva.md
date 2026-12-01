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
- Bài chủ đề chống cháy nổ (không gian công nghiệp đặc thù): video không có cảnh hợp, nên vẽ bằng Python (`ve_so_do.py`), ghi rõ "minh họa vẽ bằng Python".
- Phiên 01/12/2026: `matplotlib` chưa có, và Pillow hệ thống (`/usr/lib/python3/dist-packages`) lỗi `_imaging`. Sửa bằng `python -m pip install -q --upgrade --force-reinstall pillow` rồi `python -m pip install -q matplotlib`. Canva MCP không có trong phiên, YouTube bị proxy chặn, TikTok ra toàn quảng cáo đối thủ có logo nên bỏ qua.

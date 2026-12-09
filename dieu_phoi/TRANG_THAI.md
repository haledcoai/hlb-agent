# Trạng thái Điều phối HLB

Cập nhật: 01/12/2026 giờ VN. Mỗi lượt đọc file này sau `DIEU_PHOI.md`. Lượt nào đổi trạng thái lớn (bài mới ĐẠT, người dùng chốt quyết định mới) thì sửa file này và commit. Lịch sử và lưu trữ (từ khóa cũ, lịch cũ, thay đổi bảng): `dieu_phoi/luu_tru.md`; việc chờ người dùng: `0_TONG_HOP_DU_AN_AI_AGENT_HLB.md` mục 9.

## Môi trường và lịch

- Lịch đang dùng (01/12/2026, tạo bằng `create_trigger` để bảng gọi được): `trig_019cLWFmhUbwU8uuqKvz7Emw` "Điều phối HLB (bảng gọi)", model sonnet, environment "HLB-Agent" (có `WP_USER`, `WP_APP_PASSWORD`, mạng tới website), **không cron**: chỉ chạy khi bảng gọi (`cau_hinh/chung.trigger_id`). Không có lượt định kỳ nào: việc dở chỉ được làm khi người dùng thao tác trên bảng hoặc bấm "Gọi lại Agent". Prompt: `dieu_phoi/prompt_lich_phien_rieng.md`. Từ 04/12/2026 lịch gắn sẵn repo nguồn (không còn `add_repo` chờ cho phép) và Agent chỉ dựa vào `trang_thai`, không dựa vào `tien_do` cũ.
- Nơi chạy (từ 09/12/2026): mặc định Máy, lịch cục bộ `dieu-phoi-hlb-tren-may` mỗi 15 phút 7:00-22:59, model Sonnet (`dieu_phoi/prompt_lich_tren_may.md`). Lịch cloud chỉ dùng khi bảng gạt sang Cloud.
- Bảng đang dùng: https://claude.ai/artifact/57apPM1U3HKFqe2PVvFsXM (từ 26/11/2026). Bảng cũ `3wRDGsubs7s2Kb75vpypmG` ở tổ chức Claude khác, không dùng. Sửa `dieu_phoi/bang-dieu-phoi.html` thì phải đăng lại bảng.

## Trạng thái từ khóa

- Trạng thái thật của từng từ khóa đọc trên bảng, không ghi lại ở đây.
- 26/11/2026 người dùng chốt xóa sạch dữ liệu cũ trên bảng; 11 từ khóa cũ có dấu `da_xoa/<id>` để `doi_chieu_bang.py` không nạp lại. 30/11/2026 người dùng chốt xóa file bài blog và danh mục cũ trên repo (commit e66edd7); bản nháp WordPress, Trang nháp 8548 giữ nguyên. 02/12/2026 người dùng chốt bỏ danh mục 0.6m (website chưa có sản phẩm chống cháy nổ): Trang nháp 8549 vào Thùng rác, xóa Media 8551-8555, viết lại bài blog 4147 (từ khóa `den-chong-chay-no-0-6m-k7m3` trên bảng).
- Người dùng nạp lại hoặc bấm Tiếp tục một từ khóa cũ: tra bảng lưu trữ ở `dieu_phoi/luu_tru.md` mục 9.2 để biết `draft_id`, bài trùng slug trên website và câu hỏi còn mở.

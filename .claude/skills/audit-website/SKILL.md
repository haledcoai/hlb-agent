---
name: audit-website
description: Audit website denlednhaxuongcaocap.com (nội dung và từ khóa bằng EmbeddingGemma 2, SEO on-page, kỹ thuật) cho bài blog, danh mục, sản phẩm, rồi đưa kết quả lên tab Audit của Bảng điều phối. Dùng khi người dùng gõ /audit-website (có thể kèm blog, danh-muc, san-pham hoặc một link), hoặc nói "audit website", "kiểm tra SEO toàn site", "quét lỗi website". Không dùng để chấm một bài nháp Bai_*.md hay DM_*.md (việc đó của danh-gia-noi-dung, danh-gia-danh-muc).
---

# Audit website HLB

Người dùng chốt 10/12/2026: gõ lệnh khi cần, chạy trên máy; kiểm nội dung + từ khóa, SEO on-page, kỹ thuật (không đo tốc độ); trang blog, danh mục, sản phẩm; kết quả chỉ ghi lên tab Audit của Bảng điều phối, Skill **không tự sửa và không tự giao việc**. Người dùng chọn lỗi trên bảng để giao Agent con hoặc tự sửa trong wp-admin.

## Đối số

`/audit-website` = toàn site. Kèm `blog`, `danh-muc`, `san-pham` (một hoặc nhiều) hoặc một link để quét một phần. Thêm `nhanh` thì chạy `--khong-embed` (bỏ so nghĩa).

## Các bước

1. `git pull` trên `main` (CLAUDE.md, Chạy trên máy). Folder có thay đổi chưa commit thì commit và push trước.
2. Chạy nền (toàn site mất 10-15 phút lần đầu, lần sau dùng bộ đệm 12 giờ):
   `python tools/audit_web.py <đối số>` (`nhanh` → thêm `--khong-embed`).
   Script chỉ đọc website. Lần đầu tải mô hình `google/embeddinggemma-2` (vài GB) vào bộ đệm Hugging Face. Script in dòng `Ghi chú: Chưa so nghĩa: ...` khi không tải được mô hình: vẫn đưa phần còn lại lên bảng và báo người dùng lý do.
3. `python dieu_phoi/audit_len_bang.py > <scratchpad>/audit.json`. File có `tong_hop` (kèm `so_phan`) và mảng `phan`.
4. Ghi lên Bảng điều phối (https://claude.ai/artifact/57apPM1U3HKFqe2PVvFsXM) bằng `db_get` rồi `db_write`:
   - `db_get audit/tong_hop` lấy `version` và `so_phan` cũ.
   - `db_write` từng phần `audit/p1` .. `audit/pN` (op `set`, dữ liệu là `phan[i]`, có `ifVersion` nếu tài liệu đã có), mỗi lần một call, nghỉ 2 giây giữa các call.
   - Phần cũ thừa (`so_phan` cũ lớn hơn N): `delete audit/p<k>`.
   - Cuối cùng `set audit/tong_hop` (bảng đọc `so_phan` từ đây, ghi sau cùng để bảng không đọc phần chưa ghi).
   - Không đụng collection `audit_xu_ly`: đó là thao tác của người dùng (Đã sửa, Bỏ qua, Đã giao).
5. Commit `.audit/<ngày>.json` (lịch sử audit, để lần sau so mới / đã hết) và push lên `main`.
6. Trả lời ngắn trong chat: số trang đã quét, số lỗi cao / vừa / thấp, số lỗi mới và đã hết, 3-5 lỗi cao đáng làm trước (bằng lời dễ hiểu), ghi chú của script, link bảng (tab Audit).

## Ngưỡng và chuẩn

- Chuẩn SEO lấy từ `tools/kiem_tra_bai.py` (title và H1 55-65 ký tự, meta 150-155, danh mục 2-6 link nội bộ). Đổi chuẩn thì sửa ở đó và file 1, không sửa trong `audit_web.py`.
- Ngưỡng so nghĩa ở đầu `tools/audit_web.py` (`TRUNG_NGHIA`, `GOI_Y_LINK`). Người dùng chốt ngưỡng mới thì sửa hằng số, ghi ngày chốt, đẩy GitHub.
- Trang mồ côi chỉ xét khi quét toàn site; trang lưu trữ (`/tu-van/`, `/du-an/`) không quét nên bài chỉ có link từ trang lưu trữ vẫn tính là mồ côi.

## Nút trên tab Audit

- **Giao Agent sửa trang này**: bảng tạo một dòng `tu_khoa` (`nguon: "audit"`, `id_bai_cu` hoặc `link_danh_muc`, `ghi_chu` liệt kê lỗi) ở trạng thái `moi`, đi đúng luồng viết lại bài cũ trong `DIEU_PHOI.md`.
- **Đã sửa**, **Bỏ qua**, **Mở lại**: ghi `audit_xu_ly/<id lỗi>`. Lần quét sau lỗi không còn thì tự thành "Đã hết".

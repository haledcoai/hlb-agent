# Điều phối: xử lý từ khóa đã xóa

Đọc khi collection `da_xoa` có tài liệu `trang_thai: "cho_xu_ly"` (`DIEU_PHOI.md` mục 3b, mục 4 bước 2). Người dùng chốt 27/10/2026.

Người dùng chỉ bấm được "Xóa hẳn" khi từ khóa đã `tam_dung`. Bảng tự xóa `tu_khoa/<id>`, `bai_viet/<id>`, các dòng `anh` và `yeu_cau` của bài, và ghi `da_xoa/<id>`.

Collection `da_xoa`, tài liệu cùng id với từ khóa đã xóa: `tu_khoa`, `file_bai`, `draft_id`, `thu_nghiem`, `xoa_nhap` (người dùng tick chuyển nháp vào Thùng rác), `anh` (mảng `{id, ten, asset_id}` các ảnh đã xóa khỏi bảng), `trang_thai` (`cho_xu_ly` | `da_xu_ly`), `luc`, `ket_qua` (Agent ghi).

Agent xử lý ở lượt kế tiếp (việc ngắn, không tính suất):
1. Xóa từng tài sản ảnh trên bảng: Artifact `action: "delete"`, `url` bảng, `path` là `asset_id`.
2. `xoa_nhap: true` và không `thu_nghiem`: chuyển bản nháp `draft_id` vào Thùng rác bằng `DELETE /wp-json/wp/v2/posts/<draft_id>` không kèm `force` (khôi phục được 30 ngày; bài danh mục `DM_*` thì `draft_id` là Trang nháp: `DELETE /wp-json/wp/v2/pages/<draft_id>`, không bao giờ đụng vào danh mục). Kiểm tra trước: bài vẫn là `draft`; đã `publish` thì không xóa, ghi `ket_qua` báo người dùng. Phiên thiếu mật khẩu WP thì ghi `ket_qua` nói rõ còn thiếu, để lượt sau làm. Không xóa ảnh trong thư viện Media.
3. Giữ trên repo file bài, `nghien_cuu/<bài>/`, `anh/<bài>/`, `.danh_gia/`: không xóa file nào.
4. Ghi `trang_thai: "da_xu_ly"`, `ket_qua` (một câu). `doi_chieu_bang.py` đọc `da_xoa` để không nạp lại bài đã xóa lên bảng.

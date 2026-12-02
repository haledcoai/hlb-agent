---
name: khong-chu-trong-anh
description: Quy tắc người dùng chốt 02/12/2026 - không ghi chữ ghi chú, nguồn, ngày, lưu ý, nhãn model hay logo trong ảnh
metadata:
  type: feedback
---

Không ghi chữ ghi chú, nguồn, ngày, lưu ý (ví dụ "Số liệu theo nguồn mở ngày..."), nhãn tên model, logo vào trong ảnh. Bảng chỉ có tiêu đề và dữ liệu; lưới ảnh ghép không nhãn (`luoi_san_pham` bỏ `nhan`, không `khung` chữ).

**Why:** người dùng xóa tay từng ảnh bị ghi chú trong ảnh trên bảng duyệt.
**How to apply:** `bang_so_sanh` không truyền `phu_de`, `ghi_chu`; ghi chú đưa vào `--chu-thich`, `--mo-ta-media`. Ảnh đại lý (Hodiled) cắt bỏ cả chữ PHILIPS và logo hãng ở rìa ảnh.

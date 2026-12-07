# ĐÁNH GIÁ: Bai_mau-nha-xuong-200m2.md (07/12/2026, vòng 1 sau góp ý "tự tra trước, hỏi sau")

Kết luận: CẦN SỬA. Tổng 89/100 (cần 95). Lỗi bắt buộc: 0.

## 2. Nên sửa
- [I2, dòng 18] Sapo 82 từ (40-80): cắt câu 3 ("Phần khó thường không nằm ở chọn mẫu...") hoặc tách đoạn.
- [D5, FAQ giấy phép, dòng 318] "Luật Xây dựng số 135/2025/QH15" chỉ có nguồn thứ cấp (hticlaw.vn); cổng chính thức không mở được. Nguồn đó nêu điều kiện quy mô (dưới 7 tầng, tổng sàn dưới 500 m², ngoài khu có quy hoạch) mà bài bỏ. Theo quy tắc người dùng chốt 07/12/2026 (văn bản không tra được nguồn chính thức thì không ghi): bỏ số hiệu luật, viết "theo quy định hiện hành về miễn giấy phép công trình cấp IV, nên hỏi cơ quan quản lý xây dựng địa phương"; phần C ghi nơi đã tra. Câu 318 dài 36 từ, ngắt.
- [D5, dòng 144, phần C mục 2] Nguồn nhansu.vn ghi "Phụ lục III" ở tiêu đề nhưng nội dung dẫn Phụ lục VIII; Nghị định 105/2025/NĐ-CP chưa có trong tieu_chuan_da_kiem.csv, chỉ có nguồn thứ cấp. Tự thử mở nguồn chính thức (vanban.chinhphu.vn, luatvietnam.vn, caselaw.vn); xác nhận được thì ghi đúng số hiệu và mục, không thì bỏ số hiệu nghị định và số phụ lục, giữ ngưỡng như "theo quy định PCCC hiện hành, nên kiểm với cơ quan PCCC".
- [D3, dòng 189] Giá 2.550.000 đồng đúng nhưng ghi "giá tham khảo ngày 21/10/2026": đổi thành 07/12/2026 (đã kiểm CSV và API).
- [D4, dòng 248, Trường hợp 1] Xưởng mộc nhiều bụi mà dùng MF 0,8: thêm câu MF thấp hơn (0,7) và số đèn khi MF 0,7 (60.000 / (6.500 x 0,6 x 0,7) = 21,98 -> 22 đèn), hoặc ghi rõ 0,8 là mức sạch. Nếu đổi số chính thì sửa đồng bộ 21 đèn, tiền đèn dòng 189, bảng 100/300/500 m², FAQ điện; tính lại bằng Python.
- [QCVN, dòng 209-220] Ghi "(ngành cơ khí, mục 2.3)" cho các dòng lắp ráp (không trừ điểm).
- [T1, dòng 272] Anchor "đèn LED nhà xưởng cao cấp 100W": đổi anchor "đèn LED nhà xưởng 100W", giữ URL.
- [G5, dòng 126, 142, 189, 242, 308, 318] Sáu câu 36-49 từ: ngắt ở dấu phẩy, nhất là dòng 189, 242.
- [S3, dòng 320-324] Kết bài thiếu "mẫu nhà xưởng 200m2": mở "Với mẫu nhà xưởng 200m2 sản xuất nhẹ trên đất rộng, chọn khung thép 1 tầng 10 x 20 m...".
- [S7, dòng 54-118, 288] Mô tả ảnh ghi vật liệu ("bê tông cốt thép", "mái tôn"): chỉ ghi điều nhìn thấy; alt viết hoa chữ đầu; thống nhất in đậm (dòng 54 in đậm, ảnh khác không). H2 "Mẫu nhà xưởng nhỏ diện tích khác" thêm một dòng [ẢNH] (sơ đồ hoặc bảng được). Đổi tên file ảnh thì liệt kê cũ -> mới trong báo cáo.
- [S12, H2 "Chi phí xây nhà xưởng 200m2 tham khảo", dòng 191-201] Thêm câu chốt ý dẫn sang phần chiếu sáng; kiểm H2 "8 mẫu" (đang kết bằng ảnh) tương tự.

## 2b. Người dùng quyết định
- Không có.

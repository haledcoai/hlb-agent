Nghiên cứu 09/12/2026. Từ khóa chính: "Đèn highbay là gì?". Không có id bài cũ trong yêu cầu, nhưng website đã có 2 bài nhắm đúng từ khóa này (mục 4).

## 1. Search intent

Người tìm muốn hiểu khái niệm: đèn highbay là loại đèn gì, treo ở đâu, khác đèn thường ra sao, có những loại nào. Intent tìm hiểu, đầu phễu, chưa hỏi giá. Cụm liên quan trên Google (100W, 150W, Rạng Đông, Philips) cho thấy một phần người đọc chuyển sang tìm sản phẩm sau khi hiểu khái niệm.

## 2. Định dạng nội dung

Bài blog kiến thức. Bằng chứng: top 7 của SerpApi (SERP Google VN 09/12/2026) đều là bài giải thích hoặc cẩm nang (rangdong.com.vn, daxin.vn, duhal.com.vn, duykhoa.vn, ledanhkhang.com, rangdongstore.vn, kosoom.vn), không có trang danh mục sản phẩm. `danh_muc.py tim "đèn highbay"` báo KHÔNG KHỚP: website không có danh mục highbay. Không chuyển sang danh mục.

Ý chung của các bài top đọc được (rangdong, daxin): định nghĩa (trần cao từ 6 m, công suất lớn, thường trên 100W), ứng dụng (xưởng, kho, nhà thi đấu, trung tâm thương mại), so với đèn cao áp metal halide và natri (độ sáng tương đương, tiết kiệm điện, bật sáng tức thì, duy trì quang thông), phân loại theo chip SMD và COB, theo dạng UFO hoặc chóa. Khoảng trống: không bài nào đọc được nói rõ ngưỡng chọn highbay hay lowbay theo độ cao, bảng công suất theo độ cao lắp, hay lỗi chọn sai đèn highbay cho xưởng bụi, nóng, ẩm.

Văn bản đã lưu ở `serp/`: 01 (rangdong, 832 từ), 02 (daxin, 975 từ), 03 (duhal, chỉ 24 từ, trang chặn). 4 bài còn lại (duykhoa, ledanhkhang, rangdongstore, kosoom) chưa tải được: proxy trả 403 hoặc không phân giải tên miền; WebFetch cũng bị chặn tên miền duykhoa.vn. Các host này cần được cho phép trong cấu hình mạng phiên nếu muốn lưu đủ.

## 3. Gộp hay tách

Từ khóa liên quan gợi ý từ Google:
- "Đèn highbay 100W", "Đèn LED highbay 150W", "Đèn Highbay 50W", "Đèn Highbay 200W Rạng Đông": theo công suất, intent chọn mua, TÁCH (thuộc danh mục công suất đã có trên website).
- "Đèn Highbay Rạng Đông", "Đèn Highbay Philips": theo hãng, TÁCH (đã có bài 2621, 5858 về Philips).
- Giữ trong bài (cùng intent khái niệm): "đèn highbay là gì", "đèn LED highbay", "đèn highbay và lowbay" (do bài cũ và top có nhắc).

## 4. Kiểm tra trùng chủ đề trên website

Website đã có 2 bài nhắm đúng từ khóa chính (cannibalization):
- **2229** https://denlednhaxuongcaocap.com/tu-van/den-led-highbay-la-gi/ "Đèn LED highbay là gì? Cấu tạo, ưu điểm, thương hiệu nổi tiếng" (xuất bản 19/03/2026, sửa 14/05/2026, khoảng 3.200 từ; H2: khái niệm, cấu tạo, so với đèn cao áp, ưu điểm, so với lowbay, ứng dụng).
- **1378** https://denlednhaxuongcaocap.com/tu-van/den-highbay-la-gi-uu-nhuoc-diem/ "Đèn Highbay là gì? 7 Thông tin quan trọng cần biết" (xuất bản 18/03/2026, sửa 14/05/2026, khoảng 1.500 từ; H2: khái niệm, ưu nhược điểm, lowbay, phân loại theo chip, chóa, màu ánh sáng, mua ở đâu).
- Liên quan, khác chủ đề: 3821 (highbay chống cháy nổ, theo lưu ý của trưởng phòng chỉ link nội bộ), 3814 (highbay 100W), 2621 và 5858 (Philips), 5296 (60W).

Hai bài cũ trùng nhau và trùng với bài mới. Viết bài thứ ba cho cùng từ khóa sẽ làm Google chọn lẫn giữa các URL.

Đề xuất: **cập nhật bài 2229 thay vì viết mới** (bài dài và đủ ý hơn, giữ URL), nội dung bài 1378 gộp vào 2229 rồi người dùng quyết định chuyển hướng 301 hoặc đổi 1378 sang từ khóa khác. Nếu người dùng vẫn muốn bài mới, outline ở `outline_de_xuat.md` dùng góc khác (chọn theo độ cao lắp và môi trường) và phải đổi từ khóa chính hoặc thay thế 1378.

## 5. Kiểm tra phạm vi

Đèn highbay dùng chủ yếu cho nhà xưởng, nhà kho, nhà thi đấu. Trong phạm vi, khi bài giữ trọng tâm nhà xưởng và nhà kho.

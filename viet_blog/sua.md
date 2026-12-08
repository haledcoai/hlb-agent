# Quy tắc Agent Blog: bước sửa bài

Dùng khi sửa `Bai_<slug>.md` theo báo cáo chấm hoặc theo góp ý của người dùng. Chỉ đọc thêm mục nào của `viet_blog/viet.md` hoặc Knowledge mà điểm cần sửa nhắc tới, không đọc lại cả bộ quy tắc.

## Sửa theo báo cáo chấm

- Sửa hết mục 1 (lỗi bắt buộc) và mục 2 (nên sửa). Không sửa mục 2b (cần người dùng quyết định), chép nguyên câu hỏi vào báo cáo trả về.
- **Tối đa 2 vòng chấm** (người dùng chốt 30/11/2026). Lần sửa sau vòng 1 thường là lần sửa duy nhất, nên sửa cho dứt điểm từng điểm, không để dở sang vòng sau.
- Vòng 2 agent chấm chỉ chấm lại phần đã đổi và các vấn đề cũ. Vì vậy chỉ sửa đúng chỗ được nêu: không viết lại đoạn không bị nêu, không đổi câu chữ ngoài phạm vi sửa.
- Mỗi điểm sửa phải đúng nguồn: số mới kiểm tra lại trên trang sản phẩm (`loc_san_pham.py` chỉ để tìm model, đường dẫn), phép tính mới tính lại bằng Python. Không bịa để lấy điểm. Thông số không tìm được nguồn thì bỏ khỏi bài, không để placeholder (người dùng chốt 07/12/2026).
- Sửa lỗi lặp ý: giữ bản ở heading đúng phạm vi, xóa các bản khác. Thêm câu mới vì một điểm sửa thì xóa câu cũ cùng ý, không để hai câu cùng nói một việc.
- Bảng ý ở phần C (Knowledge mục 10, chốt 08/12/2026): bài chưa có thì lập; ý bị chấm lặp mà chưa có dòng thì thêm dòng. Cảnh báo bảng ý của `kiem_tra_bai.py` xử lý hết như lỗi.
- Thấy agent chấm nhận định sai (đối chiếu nguồn thấy khác): không sửa theo, ghi vào mục "Bác bỏ" của báo cáo trả về, kèm nhãn agent đã dùng và nguồn nói gì. Trưởng phòng ghi nhật ký bằng `phieu_duyet.py bac-bo`.

## Sửa theo góp ý người dùng

- Sửa đúng phạm vi góp ý (`gop_y_muc` từng mục, `gop_y_bai`, `tra_loi`), giữ nguyên chữ các mục không được góp ý, giữ outline.
- Góp ý yêu cầu đổi heading thì vẫn sửa, ghi từng heading cũ và mới vào báo cáo. `kiem_tra_bai.py` báo LỖI lệch outline cho tới khi trưởng phòng lưu lại outline bằng `nghien_cuu.py luu-outline --ly-do`: LỖI này không tính. Không tự đổi heading về như cũ.

## Ảnh

Giữ nguyên dòng `[ẢNH]` của ảnh người dùng đã loại bỏ (`trang_thai: "loai_bo"` trong `anh/<bài>/anh.json`), không đổi tên file của dòng đó (`quy_trinh/anh.md`, mục "Ảnh người dùng loại bỏ").

## Kết thúc

Chạy `python tools/kiem_tra_bai.py Bai_<slug>.md` tới khi 0 LỖI (trừ LỖI lệch heading ở trên). Báo cáo liệt kê từng điểm đã sửa theo nhãn trong báo cáo chấm, để agent chấm vòng 2 đối chiếu nhanh.

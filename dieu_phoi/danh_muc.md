# Điều phối: luồng từ khóa danh mục

Đọc khi từ khóa đã nhận diện là danh mục (`DIEU_PHOI.md` mục 3c bước 1, 2), hoặc không khớp danh mục mà SERP nghiêng về trang danh mục (Agent Blog trả `CHUYEN_DANH_MUC`). Người dùng chốt 27/10/2026. Quy tắc nội dung: `6_Agent_Danh_muc_HLB.md`.

## Nhận diện sau SERP (tiếp mục 3c bước 1, 2)

3. Không khớp: làm SERP như blog. SERP cho thấy Google xếp trang danh mục ở top (intent mua hàng) và `tim` có danh mục GẦN (0,5-0,9): chuyển Agent Danh mục với danh mục gần nhất, ghi rõ trong `serp` vì sao chọn danh mục đó. SERP cho thấy intent bài blog: Agent Blog như thường. Intent danh mục (hoặc người dùng chọn `loai: "danh_muc"`) mà website không có danh mục khớp hoặc gần đúng loại đèn (người dùng chốt 05/11/2026): không dừng, giao Agent Danh mục làm như danh mục có sẵn với danh mục đề xuất (`danh_muc.py de-xuat`, `6_Agent_Danh_muc_HLB.md` Bước 0), bài ĐẠT vẫn đưa lên Trang nháp. Ghi đề xuất tên, slug, danh mục cha vào `serp` và `tien_do` để người dùng tạo danh mục. Agent không bao giờ ghi lên danh mục: người dùng tạo danh mục rồi tự chép nội dung từ Trang nháp. Không tự tạo danh mục. Ngoại lệ: danh mục (có sẵn hay đề xuất) có 0 sản phẩm thì Agent Danh mục trả `CHUYEN_BLOG`; trưởng phòng ghi lý do vào `tien_do`, đặt từ khóa về loại blog và giao Agent Blog chế độ `nghien-cuu` cho cùng từ khóa (người dùng chốt 02/12, 08/12/2026).
3b. Danh mục cha hay danh mục con theo hãng: Agent tự chọn theo `6_Agent_Danh_muc_HLB.md` Bước 0, không hỏi lại người dùng.

## Luồng Agent Danh mục

Cùng nút, cùng trạng thái với blog đến `cho_duyet_bai`, khác ở bước làm và sau đó.

| Nhận khi | Việc | Kết thúc |
|---|---|---|
| `moi`, `sua_outline` | Giao `agent-danh-muc` chế độ `nghien-cuu`: `danh_muc.py doc <link>`, chia ý Giữ/Bỏ nội dung cũ, SERP, kiểm tra trùng bài blog, outline 7 mục (`6_Agent_Danh_muc_HLB.md` Bước 1, 2). Ghi vào `serp`, `outline` bằng `dieu_phoi/outline_len_bang.py DM_<slug>.md` như bài blog; `file_bai: "DM_<slug>.md"`, `tieu_de: "Danh mục: <tên>"` | `cho_duyet_outline` |
| `cho_viet`, `sua_bai` | Giao `agent-danh-muc` chế độ `viet` hoặc `sua`: viết hoặc sửa `DM_<slug>.md`; trưởng phòng chạy vòng duyệt CLAUDE.md (thang danh mục). ĐẠT thì làm `DIEU_PHOI.md` mục 3a, thay bước 1, 2 bằng `danh_muc.py nhap DM_<slug>.md --post` (Trang nháp, ghi `draft_id` là ID trang, `link_nhap`, `link_xem`, `nhap_khop`) | `cho_duyet_bai` |
| `cho_tao_anh`, `cho_hoan_thien` | Chỉ khi bài có `[ẢNH]`, như blog. Hoàn thiện thì `danh_muc.py nhap --post` để chèn ảnh đã duyệt vào Trang nháp | `da_duyet_nhap` (người dùng đã duyệt bài trước khi làm ảnh) |

**Không ghi lên danh mục (người dùng chốt 26/11/2026).** Nội dung danh mục sau khi duyệt chỉ nằm ở Trang nháp. Trên bảng, bài danh mục không có ảnh thì ở `cho_duyet_bai` hiện nút "Duyệt, giữ ở Trang nháp" thay cho "Duyệt bài". Bấm thì bảng đặt `da_duyet_nhap` (ghi `duyet_nhap_luc`), không giao việc cho Agent. `danh_muc.py ap-dung --post` đã tắt; người dùng tự chép từ Trang nháp vào danh mục trong wp-admin. `danh_muc.py khoi-phuc` chỉ chạy khi người dùng yêu cầu trong chat.

Chạy song song: việc danh mục tính chung suất 3 từ khóa mỗi đợt với blog (`DIEU_PHOI.md` mục 4 bước 5).

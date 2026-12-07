# TỔNG HỢP DỰ ÁN AI AGENT VIẾT BÀI CHO DENLEDNHAXUONGCAOCAP.COM

Cập nhật: 01/12/2026 (thêm mục 9, lưu trữ từ TRANG_THAI). File này tóm tắt các quyết định, trạng thái và việc còn dở, để tiếp tục ở phiên làm việc khác mà không cần đọc lại toàn bộ cuộc trò chuyện.

## 1. Mục tiêu

Agent nhận bộ từ khóa, nghiên cứu SERP, lập outline gửi duyệt, viết bài, rồi đưa bản nháp lên website denlednhaxuongcaocap.com (WordPress) để người dùng duyệt và tự đăng.

## 2. Các file trong dự án

| File | Vai trò |
|---|---|
| 1_Project_Instructions_Auto_Blog_HLB.md | File gốc ngắn của Agent Blog (từ 30/11/2026): vai trò, quy tắc cốt lõi, bảng chỉ mục nào nằm ở file nào, đăng bản nháp |
| quy_tac_blog/nghien_cuu.md, viet.md, sua.md | Quy tắc Agent Blog theo bước (tách từ file 1 ngày 30/11/2026, giữ số mục cũ): nghiên cứu SERP và outline; viết, giọng văn, dữ liệu, thương hiệu, SEO; sửa bài |
| tools/loc_san_pham.py | Lọc CSV sản phẩm theo từ khóa (công suất, hãng, tên dòng), để Agent không đọc cả file CSV |
| 2_Knowledge_Du_lieu_tham_chieu_HLB.md | Thông tin HLB đã xác nhận, URL danh mục và bài Tư vấn, cách đọc trang sản phẩm, chuẩn SEO, checklist. Tải lên Project Knowledge |
| 6_Agent_Danh_muc_HLB.md | Quy tắc Agent Danh mục (27/10/2026): viết lại nội dung danh mục sản phẩm đã có, file `DM_<slug>.md`, chỉ đưa lên Trang nháp (từ 26/11/2026 Agent không ghi lên danh mục). Agent `danh-gia-danh-muc` chấm theo `quy_tac_cham_danh_muc.md` |
| tools/danh_muc.py | Công cụ Agent Danh mục: `ds`, `tim` (nhận diện từ khóa danh mục), `doc` (lưu danh mục, sản phẩm, nội dung cũ vào `nghien_cuu/DM_<slug>/`), `nhap` (Trang nháp), `ap-dung` (chỉ in phần cần chép, `--post` đã tắt 26/11/2026), `kiem-trang`, `khoi-phuc` |
| 4_Agent_danh_gia_noi_dung_HLB.md | Hồ sơ agent đánh giá: kiểm tra cơ học làm tay, phần chạy trong Claude Code (phiếu, nhật ký, hook), lịch sử, bài học, việc còn mở. Cách chấm nằm ở `.claude/agents/danh-gia-noi-dung.md` |
| 5_Agent_danh_gia_ban_claude_ai.md | Bản chấm cho Claude Project trên claude.ai, ngừng cập nhật từ 04/11/2026 (còn thang v2) |
| 3_Bang_hoi_thong_tin_co_dinh_HLB.md | Bảng hỏi thông tin cố định (8 nhóm). Đã ghi câu trả lời nhóm 1, 2 vào bảng (11/11/2026); còn 1.5, 2.2, 2.3, 2.7 và nhóm 3-8 |
| du_lieu_san_pham_HLB_<ngày>.csv | Thông số và giá 113 sản phẩm đọc từ website. Làm mới bằng `python tools/lam_moi_csv.py` (giữ một file mới nhất, bản cũ trong git) |
| bai_viet/, danh_muc/ | File bài: `bai_viet/Bai_<slug>.md` (bài blog), `danh_muc/DM_<slug>.md` (nội dung danh mục) từ 30/11/2026. `tools/duong_dan.py` tìm đúng thư mục nên lệnh ghi tên trần `Bai_<slug>.md` vẫn chạy |
| tools/wp_draft.py | Script đưa bản nháp lên WordPress qua REST API |
| tools/HUONG_DAN_DANG_NHAP.md | Hướng dẫn tạo Application Password, cách đánh dấu bản nháp |
| tools/kiem_tra_bai.py | Kiểm tra lỗi cơ học của bài (dấu gạch, từ cấm, link, độ dài SEO, định dạng số, thông số so với CSV). Thoát mã 1 khi còn LỖI |
| .claude/agents/danh-gia-danh-muc.md | Sub agent đánh giá nội dung danh mục (27/10/2026, tách khỏi agent chấm blog): Leader Content 7 năm kinh nghiệm duyệt file `DM_*.md` theo `quy_tac_cham_danh_muc.md` và `checklist_cham_danh_muc.md`, ghi phiếu, không sửa bài |
| quy_tac_cham_danh_muc.md, checklist_cham_danh_muc.md | Quy tắc, thang chấm và checklist có mã mục cho nội dung danh mục (agent `danh-gia-danh-muc`) |
| quy_tac_cham.md, checklist_cham_bai.md | Bản rút gọn quy tắc và checklist chấm bài blog (agent `danh-gia-noi-dung`) |
| .claude/agents/danh-gia-noi-dung.md | Sub agent đánh giá chất lượng bài blog: chạy script trên, đối chiếu dữ liệu, chấm 100 điểm (ĐẠT từ 95), ghi phiếu duyệt, trả báo cáo. Không sửa bài |
| CLAUDE.md | Quy tắc lúc nào cũng cần: đồng bộ code, vòng duyệt tự động (chấm, sửa, tối đa 2 vòng), mô hình phòng ban, điều cấm, và dòng chỉ đường tới `quy_trinh/` |
| quy_trinh/ | Quy trình đọc khi cần (04/11/2026): `chay_tren_may.md` (cài đặt máy Windows), `nhat_ky_cham_va_bang.md` (nhật ký chấm, cập nhật bảng, hook, lệnh cho agent đánh giá), `anh.md` (ảnh, trang duyệt ảnh), `dang_ban_nhap.md` (thủ tục đăng nháp) |
| tools/phieu_duyet.py | Ghi và kiểm tra phiếu duyệt (`.danh_gia/<bài>.json`, kèm mã kiểm tra nội dung). Kiêm các hook: chặn `wp_draft.py --post` khi chưa có phiếu ĐẠT; chỉ agent đánh giá được chạy `ghi`; đánh dấu đang chấm khi gọi agent đánh giá; ghi nhận bài vừa sửa; không cho kết thúc lượt khi bài vừa sửa chưa được chấm lại (trừ khi đang có lượt chấm) |
| .claude/agents/tao-anh.md | Sub agent chuẩn bị ảnh: ảnh sản phẩm lấy ảnh thật trên website, sơ đồ và bảng vẽ bằng Python, ảnh minh họa không gian tạo bằng Canva. Không sửa bài, không tải lên website |
| tools/tao_anh.py | Liệt kê chỗ [ẢNH], gợi ý nguồn ảnh (`phan-loai`, đối chiếu CSV), lấy ảnh sản phẩm thật, chuẩn hóa JPG 820 px (rộng 800-850, cao 400-800, tối đa 200 KB), ghi trạng thái duyệt, ghi danh sách `anh/<bài>/anh.json` (ảnh Canva lưu cả prompt), kiểm tra đủ ảnh, tên ảnh không trùng slug, alt (cần Pillow, matplotlib) |
| tools/mau_anh.py | Thư viện 7 mẫu dùng chung: lưới bố trí, bảng IP, bảng so sánh, biểu đồ cột, mặt cắt chiều cao treo và góc chiếu, các bước, ghép bố cục sản phẩm và không gian. Tự kiểm tra chữ trên hình (đè, tràn, dưới 13 px, em dash) trước khi lưu |
| anh/_prompt_canva.md | 6 prompt Canva mẫu cho cảnh nhà xưởng, cách sửa prompt khi ảnh bị trả về, cách tạo và xuất ảnh Canva (agent chỉ đọc khi dùng Canva) |
| tools/tao_anh.py thu-vien, dung-lai | Thư viện ảnh đã duyệt và đã tải lên website ở mọi bài: tìm theo từ khóa, dùng lại media có sẵn cho bài mới, không tạo mới, không tải lại (24/10/2026) |
| dieu_phoi/anh_len_bang.py | Tạo sẵn dữ liệu đưa ảnh chờ duyệt của cả bài lên tab Kiểm duyệt hình ảnh: danh sách file cần tải và mảng `writes` cho một lần ArtifactData batch |
| anh/<bài>/ | Ảnh của từng bài, `anh.json` và script vẽ sơ đồ `ve_so_do.py` (gọi mẫu trong `tools/mau_anh.py`). `wp_draft.py` đọc `anh.json`: `--post` tải ảnh lên Media, chèn vào bài và đặt ảnh đại diện |
| .danh_gia/nhat_ky.jsonl | Nhật ký chấm, chỉ thêm không ghi đè: mỗi lần chấm (điểm 6 tiêu chí, vấn đề có nhãn, phiên bản thang chấm) và mỗi lần agent đánh giá bị bác bỏ. Đã nhập lại 3 lần chấm bài "cách chọn đèn" ngày 21/10/2026 (thang v1) |
| Lịch sử chấm bài | Tab Lịch sử chấm của Bảng điều phối HLB https://claude.ai/artifact/57apPM1U3HKFqe2PVvFsXM (trang cũ JVfjfAmGtDAtZr49TFodBc ngừng cập nhật từ 22/10/2026): điểm qua các lần chấm, điểm mất theo tiêu chí, vấn đề lặp lại, lần agent bị bác bỏ, bảng lịch sử. Dữ liệu từ `phieu_duyet.py xuat`, cập nhật cuối mỗi vòng duyệt (`quy_trinh/nhat_ky_cham_va_bang.md`) |
| .claude/settings.json | Cho phép lệnh `phieu_duyet.py ghi`, `nhan`. Khai báo 6 hook: PreToolUse Bash (chặn đăng, chặn ghi phiếu ngoài agent đánh giá, chặn `--bo-qua-phieu`, `danh_muc.py khoi-phuc --post` và lệnh ghi đè file trong `.danh_gia/`), PreToolUse Edit/Write (không cho sửa tay phiếu, nhật ký, `ban_cham/`), PreToolUse Agent (đánh dấu đang chấm), SubagentStop (bỏ đánh dấu), PostToolUse (ghi nhận sửa bài), Stop (nhắc chấm lại) |

## 3. Quyết định đã chốt

Không chép lại ở đây để tránh lệch. Nguồn duy nhất:
- Thương hiệu, vai trò HLB và HALEDCO, mốc năm, liên hệ, bảo hành, đổi trả, giao hàng, chiết khấu: `2_Knowledge_Du_lieu_tham_chieu_HLB.md` mục 1, 1.1.
- Quy tắc nội dung (không link haledco.com, so sánh công bằng, không bịa, duyệt SERP và outline), cách đặt tiêu đề, slug bản nháp: `1_Project_Instructions_Auto_Blog_HLB.md` mục 2, 3, 10.
- Đăng nhập WordPress, khối ghi chú biên tập: `tools/HUONG_DAN_DANG_NHAP.md`.

## 4. Trạng thái công việc

Trạng thái từng từ khóa và bài: Bảng điều phối HLB (https://claude.ai/artifact/57apPM1U3HKFqe2PVvFsXM) và `dieu_phoi/TRANG_THAI.md`. Mục 5 dưới đây chỉ giữ chi tiết để tra cứu; từ khóa cũ, lịch cũ, thay đổi bảng chuyển từ TRANG_THAI nằm ở mục 9.

## 5. Việc còn dở (chi tiết tra cứu)

**Agent Danh mục (27/10/2026, đã xây xong, chưa chạy thử theo yêu cầu người dùng)**
- Khối trên lưới sản phẩm nằm ở trường riêng của theme, REST chưa mở: cần tên trường (hoặc nhờ người làm web mở `show_in_rest`) để ghi `khoi_tren_meta` vào `danh_muc/cau_hinh.json`. Chưa có thì người dùng dán tay.
- Chờ trả lời: có viết nội dung cho danh mục con theo hãng (Philips 150W...) không; từ khóa "đèn chống cháy nổ 20w" (không có danh mục) chuyển viết lại bài blog ID 4069?
- Chạy thử đầu tiên khi người dùng yêu cầu (đề xuất danh mục đèn LED nhà xưởng 150W).

**Bảng hỏi nhóm 1-3**
- Đã trả lời 11/11/2026: lỗi do nhà sản xuất đổi trả miễn phí; xử lý bảo hành 10-15 ngày; quy tắc 15 ngày và phí 10% áp chung mọi hãng; giao từ kho Hà Nội; hàng mẫu miễn phí cho dự án, có khảo sát công trình, không nhận lắp đặt (không nhắc trong bài).
- Đã trả lời 04/11/2026: đổi trả theo nhu cầu trong 15 ngày, phí 10%; miễn phí giao hàng tính từ văn phòng Xuân Đỉnh. Điều kiện đổi mới trong 15 ngày đầu đã có ở Knowledge mục 1.1 (xác nhận 21/10/2026).

**Chưa trả lời:** DIALux có miễn phí không, 3.5, 3.6, nhóm 4 đến nhóm 8 (người duyệt, ảnh) trong file 3.

**Placeholder còn trong bài 8514** (5 chỗ, kiểm tra 22/10/2026)
- `[CẦN KIỂM TRA]` Đối chiếu bảng độ rọi với TCVN 7114-1:2008, kèm `[LINK]` trang tra cứu (Agent tự làm). 26/10/2026: mã và tên TCVN 7114-1:2008 đã tra nguồn (có trong `tieu_chuan_da_kiem.csv`, link bản PDF thư viện Rạng Đông); giá trị lux trong bảng chưa đối chiếu vì mạng cloud chặn trang văn bản, lần sửa bài tới đọc bản PDF bằng WebFetch.
- `[CẦN KIỂM TRA]` Website có bán đèn dạng dài không.
- `[CẦN BỔ SUNG]` Phần xưởng bụi: dòng BUFO, B-series chưa có model từ IP65; có gợi ý đèn IP65/IP66 của hãng khác đang bán (Philips BY239P, BPLCE-200, BPLCE-250, Rạng Đông BD HB03L 390/250W) hay để trung lập.
- `[CẦN BỔ SUNG]` Dải nhiệt độ làm việc của dòng BUFO (trang BUFO4-150 không ghi).
- Đã giải: tùy chọn hãng chip, driver của BUFO4-150 (trang sản phẩm mục 1.1, 1.2 có ghi).

**Câu hỏi chờ người dùng từ lần chấm ĐẠT (21/10/2026):** đổi một H2 để chứa nguyên cụm từ khóa chính; hệ số MF 0,8 trong ví dụ hay thấp hơn; phần xưởng bụi như trên.

**Phần C của bài còn ghi chưa đúng thực tế** (chỉ là ghi chú cho người duyệt, xóa khi đăng): mục 4 "Ảnh cần chuẩn bị" vẫn ghi cần người dùng cung cấp ảnh, trong khi 3 ảnh đã làm xong. Sửa khi sửa bài lần tới (sửa bài phải chấm lại).

**Sau khi có đủ trả lời:** cập nhật Knowledge, sửa bài, gọi agent `danh-gia-noi-dung` chấm lại (cần ĐẠT), rồi đẩy lên bản nháp 8514 bằng lệnh:

```bash
python tools/wp_draft.py Bai_cach-chon-den-led-nha-xuong.md --update 2323 --post --draft-id 8514
```

**Ảnh bài 8514 (đã tải lên website 21/10/2026, Media 8518-8520, có alt, tiêu đề, mô tả):**
- Chuẩn ảnh (chốt 21/10/2026, dung lượng chốt 16/11/2026): JPG, rộng 800-850 px, cao 400-800 px, tối đa 200 KB, tên file như gợi ý trong bài, nội dung khớp đoạn văn. Agent `tao-anh` tự chạy sau khi bài ĐẠT.
- 2 sơ đồ vẽ bằng Python (cấp bảo vệ IP 820 x 510, lưới 5 x 8 đèn 820 x 620): xong, JPG.
- Ảnh toàn cảnh nhà xưởng (ảnh đại diện): tạo bằng Canva (media `MAHYng0gjEU`), xuất bản đầy đủ 1680 x 944 qua thiết kế Canva `DAHYnysKTTQ` trang 2, chuẩn hóa còn 820 x 461. Là ảnh minh họa AI, không phải công trình thật.
- Ảnh thiếu: agent tự tạo (kể cả ảnh minh họa thay ảnh công trình, có ghi chú). Vẫn thiếu thì `wp_draft.py` đăng với ảnh có sẵn, liệt kê ảnh thiếu trong ghi chú biên tập.
- Khâu tải ảnh lên Media (`--post`) đã chạy thật lần đầu ngày 21/10/2026, kiểm tra lại: 3 thẻ ảnh đúng URL, alt, kích thước; ảnh tải được (200, image/jpeg).
- Lưu ý khi chép sang bài gốc 2323: ảnh đại diện đang gắn ở bản nháp 8514, cần đặt lại ảnh đại diện (Media 8520) cho bài 2323.

**Việc người dùng tự làm (rà soát 22/10/2026)**
- Duyệt bản nháp 8514 trong wp-admin, xử lý các placeholder in đậm, chép sang bài gốc 2323 (bài 2323 đang công khai với tiêu đề cũ "8 Kinh nghiệm chọn đèn LED cho nhà xưởng tốt, giá rẻ"), đặt ảnh đại diện Media 8520, rồi chuyển bản nháp 8514 vào thùng rác.
- Nếu còn dùng Claude Project trên claude.ai: tải lại file 1 và file 2 bản mới (đã đổi chuẩn ảnh, thẻ ảnh có chú thích, ngưỡng 95), và file 4 nếu muốn chấm bài ở đó.
- Canva: thiết kế `DAHYnysKTTQ` ("HLB anh bai - cach-chon-den-led-nha-xuong") có trang 1 là mẫu quảng cáo Canva tự sinh, không dùng, có thể xóa trang đó.
- Việc còn mở của agent đánh giá: xem file 4 mục 11 (lệnh ghi phiếu từng bị chế độ tự động chặn, hook nhắc khi đang chấm nền, tiêu chí nên bổ sung).

**Công cụ chống lỗi thêm ngày 26/10/2026:** `tieu_chuan_da_kiem.csv` (12 mã tiêu chuẩn đã tra nguồn, có bản thay thế), `tools/nghien_cuu.py` lưu outline đã chốt và văn bản bài top SERP; `kiem_tra_bai.py` báo LỖI khi heading lệch outline hoặc có đoạn 25 từ liền nhau trùng bài top. Hai bài cũ chưa có file outline, SERP nên chưa được so.

## 6. Phát hiện trên website cần người dùng xử lý

- ~~47 model dòng B-series có bảng thông số trống~~: sai do cách đọc cũ (26/10/2026). Các trang này ghi nhãn khác ("Quang thông" thay vì "Quang thông (lm)"), `lam_moi_csv.py` đọc được đủ thông số cả 113 model.
- BUFO1-200, BUFO3-200 ghi IP40, các model BUFO khác ghi IP54.
- 4 model 150W của hãng khác cùng ghi 16.500 lm, PF 0,9, Ra 80, có thể dùng chung mẫu bảng.
- Tất cả sản phẩm Philips ghi "Bảo hành 24 tháng", trong khi Philips bảo hành theo từng model.
- Trang chính sách bảo hành ghi "đổi trả trong vòng tuần", thiếu số ngày.
- Danh mục Điện Quang 150W trống.
- Mục Tư vấn có 249 bài, file Knowledge mới liệt kê một phần.

## 7. Bài học kỹ thuật

- Giá sản phẩm lấy từ khối đầu trang của chính sản phẩm hoặc API `wc/store/v1/products?slug=...`. Không lấy từ khối "Sản phẩm liên quan" (đã từng đọc nhầm giá).
- Bảng thông số sản phẩm nằm trong thẻ `<table>` của trang, lớp CSS `table-bordered` được thêm bằng JavaScript nên không có trong HTML gốc.
- Lệnh `site:` trên Google không trả kết quả đúng cho website này, dùng ô tìm kiếm của website (`/?s=từ khóa&post_type=post`) để kiểm tra trùng chủ đề.

## 8. Lịch sử thay đổi quy tắc (chuyển từ CLAUDE.md 04/11/2026)

- **Tiêu chuẩn không tra được thì không ghi (07/12/2026, người dùng chốt):** mã TCVN, QCVN, IEC chưa tra được trên nguồn chính thức thì bỏ khỏi bài, không để `[CẦN KIỂM TRA]`; sửa `viet.md` mục 6, checklist D5, `quy_tac_cham.md`, `agent-blog.md`.
- **Tự tra trước, hỏi sau (07/12/2026, người dùng chốt):** rà 7 bản nháp thấy agent để placeholder và hỏi người dùng cả dữ liệu công khai (mã TCVN tương đương IEC 60079, lux TCVN 7114-1, thông số Philips, website có bán gì). Thêm quy tắc vào `viet.md` Bước 3, `nghien_cuu.md` mục 6, `agent-blog.md`, checklist D11 (BB): chỉ để placeholder cho thông tin nội bộ HLB hoặc đã tra mà không có nguồn, phần C ghi loại và nguồn đã tra.
- **Đồng bộ quy tắc agent viết và agent chấm (02/12/2026, người dùng đồng ý sửa):** `viet.md` mục 4 và checklist G5: giới hạn 1-2 lần mỗi kiểu chỉ áp cho câu nối ở phần Cấm ("Điều này", "Ngoài ra", "Bên cạnh đó", "Việc...", "Không chỉ... mà còn"), "nhưng", "tuy nhiên", "vì vậy" không giới hạn. Checklist S9 thêm "lời khuyên chính 1-2 câu ở đầu kết bài", từ khóa ở kết bài là ưu tiên (chỉ trừ ở S3). D7 bỏ placeholder `[CHỜ XÁC NHẬN]` (không có trong quy tắc viết), dùng `[CẦN KIỂM TRA]` hoặc không nêu. KHÔNG ĐẠT nay do `phieu_duyet.py` ra khi điểm tính ngưỡng dưới 60 (trước đó script không bao giờ ra kết luận này); bịa, sai giá, sai thông số là lỗi bắt buộc. `quy_tac_cham.md`, `quy_tac_cham_danh_muc.md` thêm quy tắc ảnh 02/12 và cập nhật mã nguồn (trước đó cũ từ 01/12, mỗi lần chấm đều báo đọc file gốc).
- **Bộ giọng văn HLB (01/12/2026, người dùng gửi và chốt):** gộp vào `quy_tac_blog/viet.md` mục 4, 5 (blog và danh mục): chân dung "kỹ sư tư vấn" (HLB vẫn là đơn vị phân phối), xưng "chúng tôi" hoặc "HLB" như cũ, "khách hàng" khi nói chính sách, B2B gọi đích danh, cấm "quý khách", "mình", "HLB chúng tôi"; sapo 2-4 câu có thông tin cụ thể, câu cuối nói bài giúp gì; câu 15-30 từ, đoạn 2-4 câu; gạch đầu dòng "**Tên mục:** mô tả"; số liệu thay tính từ, lợi ích kèm lý do, cam kết kèm điều kiện; CTA kèm lợi ích. Giữ thang chấm 100, ngưỡng 95 (không dùng thang 40 điểm của bộ quy tắc); bỏ yêu cầu khối dự án có tên, thống kê đơn hàng. Checklist thêm G9, `kiem_tra_bai.py` thêm lỗi, cảnh báo giọng văn. Áp cho bài viết hoặc sửa từ nay.
- **Ảnh thật (01/12/2026, người dùng chốt):** ưu tiên ảnh thật; được lấy ảnh sản phẩm trên trang chính hãng (nguồn `nha-san-xuat`), cắt ghép bỏ hết logo, watermark, số điện thoại, website của bên trung gian (câu cấm ảnh nhà sản xuất là agent tự thêm 22/10, đã bỏ). Python chỉ cho sơ đồ, bảng, biểu đồ, nhãn thông số hoặc ghép ảnh thật (`--kieu`); `tao_anh.py ghi`, `kiem` báo lỗi khi vẽ thay ảnh thật. Hết nguồn ảnh thật thì để trống và báo người dùng (thay quy tắc "thiếu ảnh thì tự tạo" 21/10). Agent viết không đặt chỗ ảnh không thể có ảnh thật; ảnh đại diện là ảnh thật. `tao-anh` lên sonnet. Nguyên nhân bài 20W ra 12/12 ảnh vẽ: lượt cloud bị chặn YouTube, không có Canva, ghi nhớ tao-anh tự đặt "chống cháy nổ thì vẽ Python" (đã xóa). Cloud cần thêm youtube.com, googlevideo.com, ytimg.com và tên miền các hãng vào danh sách mạng environment HLB-Agent.
- **Sửa lượt cloud bỏ việc (04/12/2026, người dùng chốt):** lịch điều phối gắn sẵn repo nguồn, không gọi `add_repo` (đòi bấm cho phép, phiên kẹt); Agent chỉ dựa vào `trang_thai`; bảng ghi đè `tien_do` khi giao việc. Chi tiết `dieu_phoi/luu_tru.md` mục 9.3.
- **Rà điều phối (01/12/2026, người dùng chốt):** trưởng phòng giao Agent con chạy nền, Agent con nào xong thì làm bước kế của từ khóa đó ngay (DIEU_PHOI mục 4 bước 5). Bảng chỉ coi `timeout` là `chua_ro`; `tool_error` có nội dung là lỗi thật (`dinh_ky`). `doi_chieu_bang.py` bỏ qua dòng `dang_*` còn khóa và dòng `can_xu_ly` thiếu file. Bỏ mã luồng ghi lên danh mục khỏi bảng và script; script ghi giờ Việt Nam. Lịch sử lịch điều phối chuyển sang `dieu_phoi/luu_tru.md` mục 9.3.
- **Gọn quy tắc, giảm token (01/12/2026):** Agent điều phối thôi đọc file này mỗi lượt, chỉ mở khi cần tra. TRANG_THAI.md rút còn phần cần làm, lưu trữ chuyển sang `dieu_phoi/luu_tru.md`; DIEU_PHOI.md tách phần hiếm dùng ra `dieu_phoi/danh_muc.md`, `xoa.md`, `tam_dung.md`, `anh.md`, `loi_dang_nhap.md`; bỏ Knowledge mục 11 (trùng checklist_cham_bai.md); agent-danh-muc đọc theo chế độ.
- **Chế độ chấm:** 22/10/2026 "chấm phần", 24/10 "kiểm lại", từ 26/10 luôn chấm đủ cả bài theo 6 tiêu chí, từ 30/11 tối đa 2 vòng và vòng 2 chỉ chấm phần đã sửa (`--che-do kiem-lai`).
- **Trang theo dõi:** từ 22/10/2026 tab Lịch sử chấm điểm và tab Kiểm duyệt hình ảnh của Bảng điều phối HLB thay trang Lịch sử chấm bài HLB cũ (JVfjfAmGtDAtZr49TFodBc) và trang Duyệt ảnh HLB cũ (`anh/trang-duyet-anh.html`). Trang cũ không cập nhật nữa.
- **Hook trên cloud:** 26/10/2026 thấy phiên thread và phiên chạy theo lịch không nạp `.claude/settings.json`. Kiểm lại 04/11/2026 bằng `tools/kiem_hook.py`: lượt lịch "Điều phối HLB" có repo sẵn ở `/home/user/hlb-agent` trước khi Claude Code khởi động, nhưng vẫn không có dấu SessionStart, tức không nạp hook.
- **Máy Windows:** trước 03/11/2026 chưa cài git, file trong `.claude/` chép tay qua `cap_nhat_agent/`. Từ 03/11 folder là bản clone của `main`, không chép tay nữa.
- **CLAUDE.md gọn lại (04/11/2026):** chỉ giữ quy tắc lúc nào cũng cần. Nhóm từ khóa chuyển vào file 1 mục 3, nội dung danh mục vào file 6, phần còn lại vào `quy_trinh/` (`chay_tren_may.md`, `nhat_ky_cham_va_bang.md`, `anh.md`, `dang_ban_nhap.md`).
- **Ảnh cắt từ video thay kho ảnh (30/11/2026, người dùng chốt):** ảnh không gian, cảnh lắp đặt lấy từ khung video thật (YouTube, rồi TikTok, Facebook, Instagram) bằng `tools/anh_video.py`, chú thích ghi nguồn ảnh (kênh, link video). Unsplash, Pixabay bỏ khỏi thứ tự tự động vì ảnh kho đã bị Google thu thập. Ghi nguồn không thay cho giấy phép: agent ưu tiên video CC và lưu link, mốc thời gian từng ảnh để gỡ nhanh khi có khiếu nại. Kiểm tra Google Lens: link ảnh trên Bảng không công khai, nên `anh_video.py kiem-google --wp` tải tạm ảnh lên Media WordPress (tên `kiem-lens-<mã>.jpg`), chạy Lens rồi xóa hẳn ngay (người dùng chốt cùng ngày).
- **Bỏ hẳn ảnh kho (30/11/2026, người dùng chốt):** không lấy ảnh từ Unsplash, Pixabay, Pexels nữa, bỏ cả ngoại lệ "chỉ dùng khi người dùng yêu cầu". `tao_anh.py` bỏ lệnh `tim-anh`, nguồn `kho-anh` khi ghi ảnh mới, `tai unsplash:`; `thu-vien` không gợi ý ảnh kho cũ. Ảnh kho đã có trong `anh.json` cũ giữ nguyên, `kiem` và `wp_draft.py` vẫn đọc được. Biến `PIXABAY_API_KEY`, `UNSPLASH_ACCESS_KEY` không còn dùng.
- **Lượt điều phối tự gọi nối tiếp:** thêm ở PR #34 (lượt còn việc tự `fire_trigger` lượt sau). Bỏ từ 05/11/2026 (người dùng chốt) vì mỗi lượt làm hệ thống đăng một dòng vào project chat. Việc còn lại để lượt dự phòng 8:04 hoặc lần người dùng thao tác trên bảng.
- **Danh mục chưa có trên website:** 27/10/2026 dừng chờ người dùng tạo danh mục. Từ 05/11/2026 (người dùng trả lời trên bảng "Đưa bài nháp lên trang") Agent Danh mục vẫn viết với danh mục đề xuất (`danh_muc.py de-xuat`) và đưa lên Trang nháp; chỉ `ap-dung` chờ người dùng tạo danh mục.
- **Tắt lượt dự phòng 8:04 (09/11/2026, người dùng chốt):** Agent tạm không cần điều phối tự động. Lịch `trig_015wH6yUw1ZwT6sW57KQANC2` tắt, giữ lại để người dùng bật lại khi cần.
- **Ô Nạp từ khóa (10/11/2026, người dùng chốt):** trước đó bảng ghi "mỗi dòng là một bài", sai với quy ước. Đúng là một nhóm từ khóa là một bài SEO: mỗi dòng một từ khóa, dòng đầu là từ khóa chính, các dòng sau là phụ, liên quan. Nhiều bài một lần thì cách nhóm bằng dòng trống; `#ID` (viết lại bài cũ) và link danh mục ghi ở dòng đầu của nhóm.
- **Dung lượng ảnh (16/11/2026, người dùng chốt):** tối đa 200 KB thay cho 300 KB; kích thước giữ rộng 800-850 px, cao 400-800 px. `tao_anh.py chuan-hoa` nén dần tới chất lượng 40, vẫn quá thì báo lỗi; `kiem` và `wp_draft.py` xem ảnh quá 200 KB là sai chuẩn.
- **Nút "Loại bỏ ảnh" (25/11/2026, người dùng yêu cầu):** tab Kiểm duyệt hình ảnh có nút Loại bỏ ảnh (bấm 2 lần) cho ảnh thừa, ghi `trang_thai: "loai_bo"`, có nút Khôi phục ảnh. Giữ dòng `[ẢNH]` trong bài (phiếu duyệt còn hiệu lực); `wp_draft.py`, `danh_muc.py nhap` bỏ hẳn ảnh và chú thích khi đẩy nháp; `tao_anh.py kiem`, `liet-ke`, `phan-loai` bỏ qua, không tạo ảnh thay thế; `kiem_tra_bai.py` và thang chấm không tính thiếu ảnh ở mục đó. Chi tiết `quy_trinh/anh.md`.
- **Nút trên thẻ ảnh đã duyệt (27/11/2026, người dùng chốt):** ảnh đã duyệt vẫn hiện đủ Duyệt, Làm lại, Loại bỏ ảnh, Bỏ chọn và ô ghi chú. Nay ảnh đã duyệt chỉ còn nút "Bỏ duyệt" (về chờ duyệt, giữ ghi chú cũ, hiện ghi chú dạng chữ); nút "Bỏ chọn" ở ảnh chờ làm lại đổi tên "Hủy làm lại". "Loại bỏ ảnh" (bỏ ảnh khỏi bài) giữ nguyên, không trùng với Bỏ chọn. Đã đăng lại bảng (bản 5).
- **Bỏ bước ghi lên danh mục (26/11/2026, người dùng chốt):** người dùng hỏi lại vì hiểu nội dung danh mục sau khi duyệt chỉ để nháp ở phần Trang. Luồng cũ (PR #16, 27/10) có nút "Duyệt, cập nhật lên danh mục" cho Agent ghi mô tả, SEO title, meta thẳng vào danh mục. Nay nút đổi thành "Duyệt, giữ ở Trang nháp" (trạng thái `da_duyet_nhap`), `danh_muc.py ap-dung --post` tắt, người dùng tự chép vào danh mục. Chưa danh mục nào từng bị ghi. Thay đổi này làm ở phiên cloud (PR #54) nên bảng mới chưa được đăng lại; 26/11 phiên trên máy đối chiếu thấy bảng còn nút cũ và đã đăng lại bảng từ `dieu_phoi/bang-dieu-phoi.html` (bản 4), bảng và repo khớp.
- **Bảng điều phối mới (26/11/2026, người dùng yêu cầu):** bảng cũ `3wRDGsubs7s2Kb75vpypmG` nằm ở tổ chức Claude khác, phiên trên máy không đọc ghi được. Đăng bảng mới https://claude.ai/artifact/57apPM1U3HKFqe2PVvFsXM từ `dieu_phoi/bang-dieu-phoi.html` (quyền `db`, `user`, `assets`), mọi file đã đổi sang link mới. Dữ liệu dựng lại từ repo: 11 từ khóa theo `TRANG_THAI.md` (SERP, outline từ `nghien_cuu/`, điểm từ `nhat_ky.jsonl`), 5 `bai_viet`, `cham_bai/tong_hop`, 20 ảnh chờ duyệt của bài 1m2 và danh mục 0.6m; `doi_chieu_bang.py` báo khớp. Lịch sử thao tác, góp ý trên bảng cũ không chuyển được. Bảng mới chưa khai báo quyền `mcp` (gọi lịch "Claude Code Remote"), nên nút gọi Agent ngay chưa chạy; `cau_hinh/chung` chưa có `trigger_id`.
- **Ghép sản phẩm với không gian (30/11/2026, người dùng chốt):** thêm mẫu `san_pham_va_khong_gian` trong `tools/mau_anh.py` (bố cục `doi` và `goc`): ảnh sản phẩm thật từ website (tự bỏ viền trắng) đặt tách ô cạnh ảnh không gian, có nhãn. Trên ảnh không ghi dòng chú thích (người dùng chốt cùng ngày); "ảnh ghép bố cục, không phải ảnh lắp đặt thực tế" chỉ ghi ở `--ghi-chu`. Không ghép như thật, không nhờ Canva hay AI đặt sản phẩm vào cảnh. Canva giữ ở vị trí cuối; xem xét bỏ khi nguồn video chạy ổn 5-10 bài mà không cần tới Canva.
- **Lịch điều phối cho bảng mới (30/11/2026, người dùng yêu cầu):** bảng báo "Chưa gọi được Agent ngay" vì thiếu `trigger_id` và quyền `mcp`. Tạo lịch `trig_01BhymF1u3wo9zf4mDy4c89n` (env HLB-Agent, không cron, không repo nguồn do tài khoản Claude chưa nhận GitHub, phiên tự `gh repo clone`), đăng lại bảng với quyền `mcp` "Claude Code Remote" / `fire_trigger`, ghi `trigger_id`. Lượt chạy thử đọc được bảng; chưa thử được bước clone repo và biến môi trường trên cloud.
- **Bịt lỗ lách phiếu (30/11/2026, người dùng chốt sau rà soát):** mọi script tắt nhận tham số viết tắt (`allow_abbrev=False`; trước đó `--pos --bo` được hiểu là `--post --bo-qua-phieu`). Hook bỏ dấu ngoặc trong lệnh trước khi so, chặn thêm `--bo-qua-phieu`, `danh_muc.py khoi-phuc --post` (ghi lên danh mục công khai) và lệnh ghi đè phiếu; hook mới chặn Edit/Write vào `.danh_gia/*.json`, `*.jsonl`, `ban_cham/` (báo cáo `bao_cao/*.md` vẫn ghi được). Lệnh ghi phiếu đòi `kiem_tra_bai.py` 0 LỖI trên đúng bản đó. `kiem_tra_bai.py` báo LỖI khi file có chữ dạng NFD và chuẩn hóa NFC trước khi kiểm (trước đó từ cấm, `[CẦN BỔ SUNG]` dạng NFD lọt qua). Phiên cloud vẫn không nạp hook nên ở cloud hai lệnh trên chỉ còn quy tắc chặn. Lưu ý: hook đọc cả chữ trong lệnh, nên sửa tài liệu có nhắc lệnh ghi phiếu thì dùng Edit, không dùng heredoc trong Bash.
- **Sửa Bảng điều phối sau rà soát (30/11/2026, người dùng chốt):** trạng thái xong (`da_duyet_nhap`, `da_ap_dung`, `san_sang_dang`) có nút Tạm dừng (rồi Xóa) và "Mở lại để sửa bài"; nút "Gọi lại Agent" hiện cả khi Agent xếp việc "lượt sau" quá 30 phút (lịch không cron) và khi `dang_*` có khóa quá 1 giờ; bài danh mục có `[ẢNH]` đi luồng "Duyệt bài, cho tạo ảnh" (`bai_len_bang.py` ghi `so_anh`); bảng đọc lại bản mới nhất trước khi ghi (không ghi đè `lich_su` của Agent, không cắt lịch sử, báo khi Agent vừa đổi trạng thái); sắp xếp theo thời điểm thay vì so chuỗi giờ UTC với +07:00; giữ chữ đang soạn ở outline sửa trực tiếp, form yêu cầu ảnh, và khi bộ gõ đang ghép chữ; lỗi `user`/`mcp` không làm đứng trang. `doi_chieu_bang.py` báo `dang_*` quá 1 giờ, ghi đúng endpoint `/pages` cho Trang nháp danh mục, dừng khi thư mục export rỗng; `anh_len_bang.py` bắt buộc `--tren-bang` để không ghi đè ảnh đã duyệt.
- **Outline lên bảng bằng script (30/11/2026, người dùng chốt):** trước đây trưởng phòng đọc `serp_bao_cao.md`, `outline_de_xuat.md` rồi tự chép vào `serp`, `outline`, nên outline trên bảng có thể khác bản Agent con viết và không ai kiểm outline trước khi tới người dùng. Thêm `dieu_phoi/outline_len_bang.py`: chép nguyên văn hai file thành JSON cho `ArtifactData update`, kiểm đủ 9 mục (danh mục 7 mục), H1 và SEO title 55-65 ký tự (meta danh mục 150-155), số ký tự ghi khớp số đếm, link nội bộ 3-5 (danh mục 2-6), không link haledco.com. Agent con tự chạy `--kiem` trước khi trả; script báo LỖI thì trưởng phòng giao lại một lần, vẫn LỖI thì `can_xu_ly`. Cùng lượt sửa `agent-blog.md`: đọc file theo từng chế độ, chỗ Instructions bảo hỏi người dùng thì ghi câu hỏi vào báo cáo, Bước 4 rà cả checklist chứ không chỉ chạy `kiem_tra_bai.py`, chế độ `viet` nhận `ghi_chu_duyet_outline`, `tra_loi` (sửa cả `DIEU_PHOI.md`, `agent-danh-muc.md`), góp ý đổi heading thì trưởng phòng lưu lại outline bằng `luu-outline --ly-do`.
- **Thư mục file bài (30/11/2026, người dùng chốt):** file bài không còn để ở gốc repo: bài blog vào `bai_viet/`, nội dung danh mục vào `danh_muc/` (cùng chỗ với `DM_<slug>.json`). Thêm `tools/duong_dan.py` (`tim_bai`, `tat_ca_bai`); `kiem_tra_bai.py`, `phieu_duyet.py`, `wp_draft.py`, `danh_muc.py`, `tao_anh.py`, các script `dieu_phoi/` nhận cả tên trần lẫn đường dẫn mới. `bai_len_bang.py`, `outline_len_bang.py` không còn lấy thư mục của file bài làm gốc repo; `kiem_tra_bai.py` tìm CSV ở gốc repo. Phiếu `.danh_gia/`, `nghien_cuu/`, `anh/` vẫn theo tên file nên không đổi.
- **Xóa dữ liệu danh mục cũ (30/11/2026, người dùng chốt):** xóa `danh_muc/DM_*.md`, `danh_muc/DM_*.json` và `nghien_cuu/DM_*` của 2 danh mục (đèn chống cháy nổ 0.6m, đèn LED nhà xưởng 150W), giống lần xóa bài blog. Trang nháp 8548, 8549 vẫn còn trên WordPress; phiếu `.danh_gia/DM_*` và `anh/DM_*` giữ lại.
- **Bỏ danh mục đèn chống cháy nổ 0.6m (02/12/2026, người dùng chốt):** website chưa có sản phẩm, danh mục chống cháy nổ nào, nên không làm trang danh mục. Trang nháp 8549 vào Thùng rác, xóa hẳn Media 8551-8555 (chỉ trang 8549 dùng). Từ khóa chuyển sang viết lại bài blog 4147; khi có sản phẩm chống cháy nổ thì mới viết danh mục.
- **Làm lại Agent cho nhanh, ít token (30/11/2026, người dùng chốt qua phỏng vấn):** (1) đưa từ khóa vào là Agent làm ngay, qua Bảng điều phối hoặc chat trên máy; bảng gọi hỏng thì tự thử lại một lần, báo lỗi và hiện nút Gọi lại Agent ngay (trước đó chờ 65 phút); lượt chạy làm theo đợt tới hết việc, không để "làm ở lượt sau". (2) Agent điều phối không đọc lại việc của Agent con, chỉ đọc KẾT LUẬN và kết quả script. (3) Giữ 3 lần duyệt riêng: outline, bài, ảnh. (4) Agent viết tự rà `checklist_cham_bai.md`; tối đa 2 vòng chấm, vòng 2 chỉ chấm phần đã sửa. (5) Quy tắc sắp 3 tầng: luôn nhớ trong `.claude/agents/agent-blog.md`, theo bước ở `quy_tac_blog/`, kiểm bằng `kiem_tra_bai.py`; CSV lọc bằng `tools/loc_san_pham.py`. Làm agent-blog trước, chạy ổn thì làm `agent-danh-muc` và hai agent chấm. (6) Agent điều phối dùng sonnet: lịch cloud vốn đã sonnet, phiên chat trên máy đặt mặc định `"model": "sonnet"` trong `.claude/settings.json` (trước đó Opus). (7) Mỗi đợt tối đa 3 từ khóa chạy song song.
- **Nguồn ảnh, alt và chú thích (01/12/2026, người dùng chốt):** (1) ảnh người dùng gửi sẽ lấy từ folder Google Drive, người dùng cấp sau. (2) Ảnh bài cũ trên website đã chọn lọc, chỉ cần hợp đoạn văn mới, bỏ điều kiện loại logo, chữ, công trình HLB. (3) Thư viện ảnh đã duyệt chuyển xuống sau video, tối đa 1 ảnh mỗi bài. (4) Khung video: logo hãng sản xuất trên thân đèn chỉ giữ khi là hãng HLB đang bán hoặc đoạn văn đang viết về sản phẩm của hãng đó (ví dụ MPE, Duhal), đoạn chung chung mà logo hãng HLB không bán thì loại; chữ, logo, số điện thoại của đại lý, nhà phân phối, bên kinh doanh khác thì loại. (5) Bỏ ghi "ảnh minh họa" cho ảnh Canva (`wp_draft.py` thôi thêm vào chú thích và mô tả Media; `kiem` bỏ kiểm alt "công trình HLB"). (6) `tao-anh` tự viết alt, chú thích, mô tả Media theo ảnh thật và ngữ cảnh đoạn văn: `tao_anh.py ghi` và `dung-lai` bắt buộc `--alt`, `--chu-thich`; `anh.json` thêm `chu_thich`, `mo_ta_media`; ảnh cũ chưa có thì `wp_draft.py` lấy mô tả trong `[ẢNH]`.
- **Không chữ trong ảnh (02/12/2026, người dùng chốt):** ảnh không có dòng nguồn, ngày, lưu ý, chân trang; ghi ở chú thích bên ngoài. Logo hãng khác HLB trên ảnh sản phẩm thì xóa. Ghi ở `quy_trinh/anh.md` và agent `tao-anh`.
- **Ghi chú dưới ảnh, đúng ngữ nghĩa ảnh (02/12/2026, người dùng chốt):** hạn chế chữ trong ảnh: không phụ đề, chân trang, nhãn ô ảnh ghép (`mau_anh.py` báo lỗi khi truyền `phu_de`, `ghi_chu`, `nhan`, `nhan_nen`). Ghi chú (nguồn, ngày, lưu ý) là trường riêng `--ghi-chu-duoi-anh`, `wp_draft.py` in "Ghi chú: ..." dưới ảnh, không lẫn vào chú thích, alt, mô tả Media. Tên file, alt, chú thích chỉ tả điều ảnh cho thấy; tên gợi ý tả sai thì `tao-anh` đổi tên với `--ly-do-doi-ten`. Ghi ở Knowledge 9.5, `quy_trinh/anh.md`, agent `tao-anh`, `checklist_cham_bai.md` S7. Cùng ngày: không viết tên model, tên hãng trong ảnh, kể cả bảng so sánh (dùng "Mẫu 1, Mẫu 2..." theo thứ tự mục trong bài, tên model ở chú thích).
- **Bỏ nút "Đã duyệt ảnh xong" (02/12/2026, người dùng chốt):** người dùng duyệt từng ảnh xong mà bài vẫn đứng ở chặng Duyệt ảnh, phải bấm thêm nút. Nay `dieu_phoi/bang-dieu-phoi.html` tự chuyển từ khóa sang `cho_hoan_thien` và gọi Agent khi mọi ảnh đã duyệt hoặc loại bỏ, không còn ảnh thiếu; bỏ nút "Mở tab Kiểm duyệt hình ảnh" bị lặp. Bảng đã đăng lại (bản 13). Ghi ở `dieu_phoi/anh.md`.
- **Mẫu ghép nhiều model (01/12/2026, người dùng chốt):** thêm `mau_anh.luoi_san_pham`: lưới 2-9 ảnh sản phẩm thật từ website, tự làm trắng nền, cắt viền, có hoặc không nhãn model, tiêu đề, khung ô. `tao-anh` dùng cho chỗ ảnh nói về nhiều model thay vì Canva.

## 9. Việc còn chờ người dùng

Lịch cũ, từ khóa cũ, lịch sử bảng và phần lịch sử bỏ khỏi DIEU_PHOI nằm ở `dieu_phoi/luu_tru.md` (chỉ để tra lại).


- Bảng hỏi thông tin cố định: nhóm 2 còn chờ (lỗi NSX có mất phí, ai chịu ship/tháo lắp bảo hành); nhóm 3-8 chưa trả lời.
- Phát hiện website cần người dùng sửa: BUFO1-200, BUFO3-200 ghi IP40; 4 model 150W hãng khác chung 16.500 lm; Philips ghi chung "BH 24 tháng"; trang bảo hành thiếu số ngày đổi trả; danh mục Điện Quang 150W trống.
- Agent Danh mục (PR #16) chưa chạy thử với danh mục thật.

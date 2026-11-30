# Làm lại Agent viết nội dung blog (agent-blog): ghi chép phỏng vấn
Ngày: 30/11/2026 · Mục tiêu: chốt những gì cần đổi ở agent-blog (nghiên cứu, outline, viết, giọng văn, sửa, phối hợp với agent chấm) trước khi sửa file.
Trạng thái: xong (30/11/2026). Câu 9 "còn điều gì chưa hỏi": người dùng trả lời "Tạm thời không", chưa đổi gì ở chất lượng nội dung. Các quyết định đã đưa vào repo cùng ngày (agent-blog, quy_tac_blog/, CLAUDE.md, DIEU_PHOI.md, agent chấm, Bảng điều phối, lịch cloud, .claude/settings.json).

Bối cảnh: 30/11/2026 đã xóa 4 bài blog cũ và `nghien_cuu/Bai_*` trên repo (commit e66edd7). Agent hiện tại: `.claude/agents/agent-blog.md` (3 chế độ nghien-cuu, viet, sua; model sonnet), quy tắc nội dung ở `1_Project_Instructions_Auto_Blog_HLB.md` và `2_Knowledge_Du_lieu_tham_chieu_HLB.md`.

## Tóm tắt các quyết định
- Vấn đề chính: Agent làm quá lâu, tốn token; giao cho Agent điều phối mà lâu không thấy làm; mỗi lần Agent con xong, Agent điều phối lại vào xem (Câu 1).
- Chậm ở cả hai khâu: chờ Agent bắt đầu và Agent chạy lâu (Câu 2).
- Đưa từ khóa vào là Agent làm ngay, không chờ (Câu 4).
- Điều phối không đọc lại việc Agent con, tin script kiểm (Câu 4).
- Giữ 3 điểm duyệt riêng: outline, bài, ảnh (Câu 4).
- Agent viết tự rà checklist; chấm tối đa 2 vòng; vòng 2 chỉ chấm phần đã sửa (Câu 4, thay quy tắc "luôn chấm đủ cả bài" 26/10).
- Quy tắc sắp 3 tầng: luôn nhớ trong file agent, theo bước đọc khi cần, kiểm bằng script; làm agent-blog trước (Câu 5).
- Đưa từ khóa vào qua Bảng điều phối hoặc chat trên máy, cả hai đều chạy; bảng phải gọi Agent chắc chắn và báo lỗi khi hỏng (Câu 6).
- Agent điều phối chuyển từ Opus sang sonnet, Agent con giữ model; Claude tự cập nhật (Câu 7).
- Chạy song song tối đa 3 từ khóa mỗi lượt, từ khóa chờ duyệt không chặn từ khóa khác (Câu 8).

## Các câu hỏi
### Câu 1 · Lý do làm lại
- Hỏi: Điều gì làm bạn không hài lòng nhất với cách làm hiện tại?
- Đã chốt: "Tôi thấy thời gian làm của Agent rất lâu, đôi khi giao cho Agent điều phối mà mãi sau không thấy làm. Cứ Agent con làm xong là Agent điều phối lại phải vào xem, điều đó gây tốn thời gian và token chăng?" Lý do chính là tốc độ và token, không nói về chất lượng bài.
- Còn bỏ ngỏ: không.

### Câu 2 · Chậm ở khâu nào
- Hỏi: Chậm nhất ở (a) chờ Agent bắt đầu sau khi bấm trên bảng, (b) Agent chạy lâu mới xong bài, hay (c) cả hai?
- Đã chốt: (c) cả hai. Không ước lượng thời gian.
- Còn bỏ ngỏ: không.

### Câu 3 · Giao việc ở đâu
- Hỏi: Giao từ khóa thẳng trong chat Claude Code trên máy (bảng chỉ để xem, duyệt) thay vì qua Bảng điều phối + phiên cloud?
- Đã chốt: chưa trả lời trực tiếp. Người dùng hỏi rộng hơn: "Tôi có nhiều Agent thực hiện nhiều công việc khác nhau. Làm sao để các Agent đó làm việc nhanh hiệu quả", muốn Claude đưa gợi ý tổng.
- Đề xuất, chưa chốt: 7 gợi ý ở mục "Gợi ý tổng" bên dưới.
- Còn bỏ ngỏ: người dùng chọn gợi ý nào áp dụng -> người dùng.

## Gợi ý tổng (đề xuất của Claude, 30/11/2026, chưa chốt)
1. Bỏ khâu chờ: giao việc thẳng trong chat trên máy; nếu vẫn giao qua bảng thì bảng phải gọi được phiên ngay (hiện lịch không có cron, gọi hụt là chờ tới khi bấm lại).
2. Điều phối không đọc lại việc của Agent con: tin báo cáo + script kiểm (`kiem_tra_bai.py`, `outline_len_bang.py --kiem`), chỉ mở file khi script báo lỗi.
3. Bớt điểm dừng chờ duyệt: chỉ dừng 2 lần (outline, bài + ảnh cùng lúc).
4. Bớt vòng chấm: Agent viết tự rà checklist trước, chấm tối đa 2 vòng; vòng 2 chỉ chấm lại phần đã sửa (đổi quy tắc "luôn chấm đủ cả bài" 26/10).
5. Bớt token đọc mỗi lần gọi: mỗi Agent một file quy tắc ngắn riêng; CSV sản phẩm lọc bằng script, chỉ đưa dòng liên quan.
6. Đúng model cho đúng việc: haiku cho việc máy móc (SERP, ảnh), sonnet viết và chấm.
7. Chạy song song: nhiều từ khóa cùng lúc, mỗi từ khóa một phiên hoặc Agent con riêng.

### Câu 4 · Chọn gợi ý trong "Gợi ý tổng"
- Hỏi: Áp dụng gợi ý nào?
- Đã chốt:
  - Gợi ý 1: "Mỗi khi đưa từ khóa vào là Agent làm việc luôn chứ không cần chờ gì." (Người dùng vẫn đưa từ khóa vào, Agent phải nhận ngay.)
  - Gợi ý 2: đồng ý (điều phối không đọc lại việc Agent con, tin script kiểm).
  - Gợi ý 3: KHÔNG gộp. "Người dùng phải duyệt outline, duyệt bài, duyệt ảnh theo từng giai đoạn", giữ 3 điểm duyệt riêng.
  - Gợi ý 4: đồng ý (Agent viết tự rà checklist, tối đa 2 vòng chấm, vòng 2 chỉ chấm phần đã sửa).
  - Gợi ý 5: cần gợi ý cụ thể hơn; yêu cầu: "làm sao để Agent nhớ và làm đúng là được".
- Còn bỏ ngỏ: gợi ý 6 (model), 7 (song song) chưa trả lời -> người dùng. Gợi ý 1: đưa từ khóa vào ở đâu (bảng hay chat) -> người dùng.

### Câu 5 · Gợi ý 5 cụ thể: Agent nhớ và làm đúng
- Hỏi: Sắp quy tắc thành 3 tầng, làm agent-blog trước rồi mới tới agent khác?
- Đã chốt: "Ok đồng ý". Ba tầng:
  1. Quy tắc luôn nhớ (không bịa, không link haledco.com, cấu trúc A/B/C, từ cấm giọng văn) viết thẳng trong `.claude/agents/agent-blog.md`, khoảng 100 dòng.
  2. Tách Instructions thành 3 file theo bước (nghiên cứu, viết, sửa), chỉ đọc file của bước đang làm. Thông tin công ty, chính sách vẫn chỉ ở file 2 mục 1.
  3. Quy tắc kiểm được bằng máy đưa vào `kiem_tra_bai.py`.
  Thêm: script lọc CSV theo từ khóa; agent viết và agent chấm dùng chung `checklist_cham_bai.md`.
  Thứ tự: agent-blog trước, chạy ổn thì làm agent-danh-muc và hai agent chấm.
- Còn bỏ ngỏ: không.

### Câu 6 · Đưa từ khóa vào ở đâu
- Hỏi: Giữ Bảng điều phối làm nơi chính (sửa để bảng gọi Agent chắc chắn chạy, báo lỗi ngay khi gọi hỏng), ngồi máy thì gõ trong chat cũng được?
- Đã chốt: "Lúc ngồi máy tính có thể dùng chat hoặc dùng trực tiếp trên Bảng điều phối." Cả hai đường đều phải chạy: bảng (gọi phiên cloud, phải chắc chắn chạy, báo lỗi khi hỏng) và chat trên máy.
- Còn bỏ ngỏ: không.

### Câu 7 · Model cho từng Agent
- Hỏi: Giữ model các Agent con, chuyển Agent điều phối sang sonnet?
- Đã chốt: "Ok đồng ý, Agent điều phối là Opus, bạn tự cập nhật cho tôi." Agent con giữ nguyên (viết, chấm blog: sonnet; chấm danh mục: opus; ảnh: haiku). Agent điều phối hiện chạy Opus, chuyển sang sonnet; Claude tự cập nhật (lịch cloud và chỗ khai báo model) khi triển khai.
- Còn bỏ ngỏ: không.

### Câu 8 · Chạy song song
- Hỏi: Mỗi lượt điều phối giao tối đa 3 từ khóa cùng lúc, mỗi từ khóa một Agent con chạy song song; từ khóa chờ duyệt không chặn từ khóa khác?
- Đã chốt: "Ok đồng ý chạy song song" (giữ con số 3).
- Còn bỏ ngỏ: không.

## Việc còn bỏ ngỏ

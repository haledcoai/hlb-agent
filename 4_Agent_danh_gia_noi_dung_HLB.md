# AGENT ĐÁNH GIÁ CHẤT LƯỢNG NỘI DUNG (HLB)

Phiên bản: 08/12/2026. File này chỉ giữ lịch sử, bài học và việc còn mở của agent đánh giá bài blog. Cách chấm chạy trong Claude Code từ `.claude/agents/danh-gia-noi-dung.md`.

---

## 1-9. Vai trò, quy trình, checklist, thang chấm, kiểm tra cơ học, báo cáo, vòng duyệt

Không chép lại ở đây (gọn lại 04/11/2026 và 08/12/2026 để không lệch với bản chạy). Nguồn:
- Vai trò, nguồn quy tắc, quy trình chấm, thang 6 tiêu chí (ĐẠT từ 95), mẫu báo cáo, ranh giới: `.claude/agents/danh-gia-noi-dung.md`.
- Checklist từng mục và quy tắc chấm khắt khe: `checklist_cham_bai.md`. Quy tắc rút gọn: `quy_tac_cham.md`.
- Vòng duyệt tự động (chấm, sửa, tối đa 2 vòng, vòng 2 chỉ chấm phần đã sửa, bác bỏ): `CLAUDE.md` mục Vòng duyệt tự động.
- Kiểm tra cơ học (dấu gạch, từ cấm, link, độ dài SEO, định dạng số, thông số so với CSV): `tools/kiem_tra_bai.py`, nguồn quy tắc ở Knowledge mục 5, 7, 8.4.
- Phiếu duyệt, nhật ký chấm, hook: danh sách file ở `0_TONG_HOP_DU_AN_AI_AGENT_HLB.md` mục 2, cách dùng ở `quy_trinh/nhat_ky_cham_va_bang.md`.
- Điểm đang chờ người dùng xác nhận: `0_TONG_HOP_DU_AN_AI_AGENT_HLB.md` mục 9.

## 10. Lịch sử và bài học

Các bài viết trước khi hoàn thiện Agent sẽ được chấm lại theo thang v3 (người dùng chốt 27/10/2026). Lịch sử dưới đây là thang cũ, giữ lại để tham khảo bài học.

**Lịch sử chấm bài "cách chọn đèn LED nhà xưởng"**

| Lần | Thang | Điểm | Kết luận | Lỗi chính |
|---|---|---|---|---|
| 1 | v1 (ngưỡng 80) | 86/100 | Cần sửa | Bảo hành 2 năm áp cho mọi hàng |
| 2 | v1 | 91/100 | Cần sửa | Kết bài mâu thuẫn bảng ở Bước 2 |
| 3 | v1 | 93/100 | Đạt (theo v1) | Không có lỗi bắt buộc |
| 4 | v2 (ngưỡng 95) | 93/100, tính ngưỡng 95/100 | Đạt | 4 gợi ý nhỏ, 2 điểm chờ người dùng |

Lần chấm 98/100 sau đó không được ghi phiếu (bị chặn), và bản bài đã sửa đã quay về bản cũ. Không tính lần này.

**Lỗi lặp lại nhiều nhất** (gợi ý sửa ở gốc, trong Instructions hoặc script):
- Đoạn trả lời nhanh quá dài hoặc thiếu điều kiện.
- Ý lặp giữa các phần.
- Thuật ngữ dùng trước khi giải thích.
- Kết bài chép lại thân bài.
- H2 thiếu từ khóa chính.

**Những lần agent đánh giá sai** (để chỉnh hướng dẫn):
- Đếm 5 model 150W cùng ghi 16.500 lm. CSV chỉ có 4. Bài học: đếm bằng script trên CSV, không đếm bằng mắt.
- Gợi ý đổi đèn giả định sang 15.000 lm để "tránh trùng hãng khác", nhưng con số này vẫn trùng Rạng Đông BD HB02L 430/150W. Bài học: kiểm tra số mới trên CSV trước khi gợi ý.
- Gợi ý câu bảo hành có cụm "do nhà sản xuất", lần chấm sau lại chấm chính cụm đó là thêm điều kiện không có trong Knowledge. Bài học: câu thay thế phải bám nguyên văn nguồn.

- Lần chấm 24/10 bài 200m2 xếp "bắt buộc sửa" mức 300 lux văn phòng theo QCVN 22:2016/BYT, dựa trên trí nhớ, khi không mở được bản tiêu chuẩn. Bài học: chưa mở được nguồn thì chỉ xếp "nên sửa" kèm `[CẦN KIỂM TRA]`.

**Lưu ý khác**
- Agent đánh giá đôi khi chỉ ra đúng chỗ placeholder đã có đáp án trên website (ví dụ tùy chọn chip, driver của BUFO4-150). Nên cho agent mở trang kiểm tra.
- Agent không xem SERP, nên không kiểm chứng được "góc khác biệt so với bài top". Nên truyền kết quả nghiên cứu SERP ở Bước 1 vào cho agent.

## 11. Việc còn mở

Đã xử lý và bỏ khỏi danh sách (08/12/2026): lệnh ghi phiếu bị chặn, hook nhắc chấm lại khi đang chấm nền, rút gọn để chạy nhanh (xem git log file này).

1. **Tiêu chí nên bổ sung:** từ 27/10/2026 checklist đã có mục cho phần lớn ý dưới đây (so với bài top: E3, D10; ảnh: S7; đoạn đứng riêng vẫn hiểu: I3, S8), nhưng chưa có điểm riêng.
   - so với bài top SERP
   - chất lượng ảnh: khớp đoạn văn, alt, kích thước
   - khả năng được AI trích dẫn: đoạn trả lời nhanh và FAQ đứng riêng vẫn hiểu
   - độ mới của giá và thông số

   Tách thành tiêu chí có điểm riêng khi đã có khoảng 5-10 bài chấm theo v3. Mỗi lần đổi thì tăng phiên bản thang chấm.
2. **Câu hỏi chờ người dùng cho bài "cách chọn đèn":** đổi H2 kết bài và MF 0,8 đã chốt 26/10/2026. Còn: phần xưởng bụi gợi ý đèn IP65/IP66 của hãng khác hay để trung lập?

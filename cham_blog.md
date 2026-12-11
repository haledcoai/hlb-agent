# CHECKLIST CHẤM BÀI BLOG HLB

**Chỉ dùng cho bài blog** (`bai_viet/Bai_*.md`, mục Tư vấn). Nội dung danh mục sản phẩm (`DM_*.md`) chấm theo `cham_danh_muc.md`, không dùng file này.

| | |
|---|---|
| Phiên bản | 08/12/2026, thang chấm v3 (đổi tên từ `checklist_cham_bai.md`; thêm T8, T9, MF 0,8 cho xưởng bụi là NS) |
| Ai dùng | Agent chấm `danh-gia-noi-dung` mỗi lần chấm; Agent Blog `agent-blog` tự rà trước khi nộp bài |
| Dùng cùng | `cham_chung.md` (quy tắc rút gọn), `tools/kiem_tra_bai.py` (lỗi máy bắt được) |
| Tổng điểm | 100, ĐẠT từ 95: intent 15, dữ liệu 25, EEAT 15, thương hiệu 15, giọng văn 15, cấu trúc và SEO 15 |

Checklist không đặt quy tắc mới. Mỗi mục là một quy tắc đã có trong file 1, `viet_blog/` hoặc Knowledge (số trong ngoặc là mục của `cham_chung.md`), xếp theo 6 tiêu chí chấm để biết trừ điểm ở đâu. Khi Instructions hoặc Knowledge đổi một quy tắc có trong đây, sửa luôn mục tương ứng.

## Cách dùng

- Vòng 1 rà đủ mọi mục. Vòng 2 và lần chấm lại sau góp ý của người dùng chỉ rà các mục liên quan tới phần đã sửa (người dùng chốt 30/11/2026, tối đa 2 vòng). Agent Blog cũng tự rà checklist này trước khi nộp bài.
- Mỗi mục nhận một trong bốn kết quả:
  - **Đạt**
  - **Chưa đạt**: phải thành một vấn đề ở mục 1, 2 hoặc 2b của báo cáo, ghi kèm mã mục (ví dụ "D4").
  - **Không áp dụng**: bài không có phần đó, ví dụ bài không so sánh hãng thì bỏ T4.
  - **Chưa kiểm tra**: không mở được nguồn. Ghi ở mục 4 của báo cáo, không tính là Đạt.
- Cột Mức: **BB** là lỗi bắt buộc sửa, **NS** là nên sửa, **2b** là việc người dùng quyết. Lỗi chỉ dựa trên trí nhớ mà chưa mở được nguồn thì không xếp BB, xếp NS; nếu là thông số hay mã tiêu chuẩn thì gợi ý bỏ câu đó, không gợi ý `[CẦN KIỂM TRA]` (file 1 mục 4, 08/12/2026).

## Quy tắc chấm khắt khe

1. Một tiêu chí chỉ được điểm tối đa khi mọi mục của tiêu chí đó là Đạt hoặc Không áp dụng.
2. Mỗi vấn đề nên sửa trừ ít nhất 1 điểm, mỗi lỗi bắt buộc trừ ít nhất 2 điểm, ở đúng tiêu chí của mục. Một vấn đề chỉ trừ ở một tiêu chí.
3. Cùng một lỗi lặp ở nhiều chỗ: ghi một vấn đề, liệt kê đủ mọi vị trí để Agent Blog sửa hết một lần.
4. ĐẠT nghĩa là bài đăng được mà người dùng không phải sửa thêm câu chữ hay số liệu. Còn nghi ngờ về một con số thì kiểm tra cho xong, hoặc xếp vấn đề, không cho qua.

## 1. Search intent (intent, 15 điểm)

| Mã | Kiểm tra | Mức |
|---|---|---|
| I1 | Câu trả lời chính nằm trong 2-3 đoạn đầu (6) | NS |
| I2 | Sapo 2-4 câu, 2,5-3 dòng (khoảng 40-80 từ), có ít nhất một thông tin cụ thể, câu cuối nói bài giúp người đọc gì, từ khóa chính ở câu đầu tiên, nhấn đúng ý tiêu đề, khái quát cả bài, không giới thiệu chung về đèn LED hay về công ty, không mở bằng định nghĩa sách giáo khoa (4) | Thiếu từ khóa ở câu đầu BB (script); còn lại NS |
| I3 | Đoạn trả lời nhanh ngay sau sapo (hoặc gộp với sapo), 40-60 từ, đúng dạng theo loại truy vấn, có số hoặc tiêu chí kèm điều kiện, đọc tách riêng vẫn hiểu (6) | NS |
| I4 | Bài đáp đúng ý định tìm kiếm của từ khóa chính. Từ khóa hợp làm trang danh mục, sản phẩm, hoặc trùng bài đã có thì không tự đổi (`viet_blog/nghien_cuu.md` mục 3, Nhóm từ khóa) | 2b |
| I5 | Phương án phù hợp nhất với trường hợp phổ biến được đưa trước (6) | NS |

## 2. Dữ liệu và nguồn (du_lieu, 25 điểm)

| Mã | Kiểm tra | Mức |
|---|---|---|
| D1 | Mọi thông số khớp trang sản phẩm của đúng model (CSV chỉ là mục lục để tra nhanh, CSV khác trang thì theo trang, chốt 07/12/2026), không áp cho cả dòng hay cả mức công suất (4). Tra bằng `kiem_tra_bai.py --tra`, đếm model bằng script | BB |
| D2 | Số suy ra không trình bày như số công bố. Ước tính ghi "ước tính", lm/W tự tính ghi "tính từ thông số công bố" (4) | BB |
| D3 | Giá lấy ở khối đầu trang của chính sản phẩm, ghi "giá tham khảo tại thời điểm [ngày]", nhắc giá đổi theo số lượng và thời điểm, không nêu % giảm giá. Hãng khác: khoảng giá thị trường có nguồn (4) | Sai giá BB, thiếu ngày hoặc thiếu câu lưu ý NS |
| D4 | Tính lại mọi phép tính bằng Python. Đủ giả định; UF khoảng 0,8; MF theo môi trường (Knowledge 8.2, chốt 07/12/2026: sạch 0,8, bụi trung bình 0,7, bụi nhiều 0,6) kèm lý do chọn; số đèn làm tròn lên; có lưu ý cần mô phỏng DIALux theo mặt bằng thật (4) | Tính sai BB; thiếu giả định hoặc lưu ý, MF 0,8 cho xưởng có bụi NS (người dùng chốt 08/12/2026) |
| D5 | Mã tiêu chuẩn có trong `tieu_chuan_da_kiem.csv` hoặc có nguồn; không tra được thì không ghi mã, không để `[CẦN KIỂM TRA]` cho mã (chốt 07/12/2026). Giá trị cụ thể (mức lux) đúng văn bản. Không dùng bản đã bị thay thế (4) | Sai giá trị (đã mở nguồn) BB, bản cũ NS |
| D6 | Bảo hành: HALEDCO và dòng BUFO, B-series, B8 DX 2 năm; hãng khác thường 2 năm; Philips theo từng model, không viết chung 24 tháng (2) | Sai thời hạn BB, thêm điều kiện ngoài nguồn NS |
| D7 | Chính sách, dịch vụ chỉ dùng những gì được phép (2). Điểm đang chờ xác nhận (file tổng hợp mục 9) thì không nêu, hoặc để `[CẦN KIỂM TRA: ...]` | BB |
| D8 | Không có câu cấm chép từ website (3) | BB |
| D9 | Không bịa dự án, khách hàng, chứng nhận, số liệu thị trường. Kiến thức chung (IP, Ra, PF, tuổi thọ, góc chiếu) viết đúng (4) | BB |
| D10 | Không chép câu, đoạn, bảng của bài đối thủ. Script: trùng từ 25 từ liền nhau là LỖI, từ 10 từ là cảnh báo (4) | 25 từ BB, 10 từ NS |
| D11 | Mỗi `[CẦN BỔ SUNG]`, `[CẦN KIỂM TRA]` ở phần B là thông tin nội bộ chỉ HLB biết; phần C ghi nguồn đã tra (`viet.md` "Tự tra trước, hỏi sau", chốt 07/12/2026). Agent chấm tự thử tra: tìm được trên website HLB, website hãng, văn bản tiêu chuẩn hoặc trang bán hàng công khai thì là lỗi. Thông số, chỉ số kỹ thuật không có nguồn phải bị bỏ khỏi bài (chốt 07/12/2026): còn placeholder cho thông số, hoặc câu kiểu "trang chưa công bố", "thông số chưa đồng nhất", "không công bố" trong phần B là lỗi. Không gợi ý thêm lại thông số đã bị bỏ vì thiếu nguồn | BB |

## 3. Chuyên môn và EEAT (eeat, 15 điểm)

| Mã | Kiểm tra | Mức |
|---|---|---|
| E1 | Mỗi khuyến nghị có lý do đi kèm, người đọc hiểu vì sao chọn như vậy | NS |
| E2 | Có nói khi nào phương án KHÔNG phù hợp | NS |
| E3 | Có ít nhất một điểm chuyên sâu mà bài top chưa có. Đối chiếu `nghien_cuu/<bài>/serp/`; thư mục trống thì ghi Chưa kiểm tra | NS |
| E4 | Có kinh nghiệm thực tế: tình huống phổ biến, lỗi hay gặp, cách xử lý tại công trình, ví dụ cụ thể dùng được ngay; không bịa tên dự án, khách hàng (viet.md mục 1.1, EEAT) | NS (bịa dự án: D9) |

## 4. Thương hiệu và tuân thủ (thuong_hieu, 15 điểm)

| Mã | Kiểm tra | Mức |
|---|---|---|
| T1 | HLB phân phối đèn LED của nhiều thương hiệu (HALEDCO, Philips, Rạng Đông, Điện Quang). Không "HLB sản xuất", "HLB lắp ráp", "nhà máy của chúng tôi". "Đèn do HALEDCO sản xuất" là đúng. Không dùng "dòng cao cấp"; BUFO, B-series, B8 DX gọi theo tên dòng; được ghi "HLB phân phối, lắp ráp tại nhà máy HALEDCO", Graphene, TCPlus 5s kèm "theo công bố của HALEDCO" (08/12/2026) (2) | BB |
| T2 | Mốc 2011 gắn HALEDCO, 2018 gắn HLB; không cộng gộp, không tự tính "X năm kinh nghiệm" (2) | BB |
| T3 | Chỉ dùng hotline 0967569588, 02437 918 122 và email denlednhaxuongcaocap@gmail.com, đúng chỗ dùng (2) | BB |
| T4 | So sánh hãng: cùng công suất, cùng loại đèn, cùng tiêu chí, có nguồn; ô thiếu để "-", tiêu chí nhiều model thiếu thì bỏ (chốt 07/12/2026); nêu cả giới hạn của HLB; kết "Chọn A khi..., chọn B khi..."; không hãng thắng chung cuộc, không nói xấu (5) | BB |
| T5 | Không link, không nhắc haledco.com; không link website hãng đèn hay cửa hàng (1, 5) | BB |
| T6 | Hãng không bán trên website: chỉ nêu điểm tốt khi cần, ghi "theo thông tin công bố của hãng", không so với HLB (5) | NS |
| T7 | Mọi bài có CTA ở cuối kết bài, 1-2 câu, nói khách gửi gì và nhận gì, có từ gợi hành động, chỉ nhắc dịch vụ được phép (4) | Thiếu CTA NS |
| T8 | Cấp IP chọn theo môi trường (khô sạch IP40, bụi vừa IP54, bụi nhiều IP65, rửa áp lực, ngoài trời IP65-IP66), liệt kê mẫu đạt của mọi hãng theo IP từng model; không viết IP40 là chuẩn chung cho mọi xưởng, không gợi ý một hãng thay vì theo mức IP (5, chốt 08/12/2026) | NS |
| T9 | Bài toplist: mỗi mục cùng cấu trúc (thông số chính, giá tham khảo, hợp loại nhà xưởng nào, lưu ý khi chọn), không chấm điểm, không xếp hạng (5, Knowledge 8.5) | NS |

## 5. Giọng văn (giong_van, 15 điểm)

| Mã | Kiểm tra | Mức |
|---|---|---|
| G1 | Đọc như chuyên gia 7-10 năm: câu cụ thể, không câu rỗng, câu lấp chỗ, không quảng cáo quá đà (6) | NS |
| G2 | Không lặp ý giữa các phần; mỗi phần đúng phạm vi của heading (6). Soi kỹ mục "Lỗi hay gặp" và FAQ (hay lặp thân bài nhất), ý an toàn nhắc nhiều lần. Ghi đủ mọi vị trí và nói rõ bản nào giữ (heading đúng phạm vi), bản nào xóa. Đối chiếu bảng ý ở phần C (Knowledge mục 10, chốt 08/12/2026) và cảnh báo bảng ý của script; ý bị lặp mà bảng ý không có dòng thì ghi thêm vào vấn đề để Agent Blog bổ sung | NS |
| G3 | Thuật ngữ theo Knowledge mục 7, giải thích ngắn ở lần đầu, thống nhất cả bài (6) | NS |
| G4 | Xưng "chúng tôi" hoặc "HLB", gọi người đọc là "bạn" ("khách hàng" khi nói chính sách, báo giá; nhóm B2B gọi đích danh); không "quý khách", "mình", "HLB chúng tôi"; tiếng Việt đơn giản, không dịch gượng (6) | NS |
| G5 | Câu 15-30 từ (từ 35 từ phải ngắt); đoạn 2-4 câu, 2,5-3 dòng, không quá 4 dòng (khoảng 80 từ); quan hệ từ dùng đa dạng để nối mạch, không dồn vào một kiểu; câu nối "Điều này", "Ngoài ra", "Bên cạnh đó", "Việc...", "Không chỉ... mà còn" mỗi kiểu không quá 1-2 lần ("nhưng", "tuy nhiên", "vì vậy" không giới hạn số lần); định dạng số đúng (4) | NS |
| G6 | Bài lắp đặt, đấu nối có lưu ý an toàn điện và làm việc trên cao đúng ở bước có rủi ro (6) | NS |
| G7 | Không em dash, en dash, emoji, từ tuyệt đối, cụm văn mẫu AI (6) | BB |
| G8 | Liệt kê từ 3 ý dùng gạch đầu dòng, mục mô tả viết "**Tên mục:** mô tả"; ý chính, con số quan trọng in đậm, không in đậm dày đặc (4) | NS |
| G9 | Giọng kỹ sư tư vấn (6, bộ giọng văn 01/12/2026): số liệu hoặc căn cứ thay tính từ chung, tính từ quảng cáo ("cao cấp", "nổi trội") không đứng một mình; lợi ích kèm lý do ("nhờ ..."); cam kết kèm điều kiện; dám khuyên phương án an toàn hoặc rẻ hơn khi đúng; thân bài tư vấn, phần bán dồn về cuối; không từ làm yếu "khá tốt", "tương đối tốt"; FAQ có/không mở bằng "Có." hoặc "Không."; cụm từ khóa không lặp nguyên quá 2 lần trong một đoạn | NS |
| G10 | Không đưa quy trình nghiên cứu vào phần B: ngày quét, số truy vấn SERP, cách lọc mẫu, nhãn mức xác minh, câu giải thích ký hiệu bảng, lý do xếp thứ tự, "bài không chấm điểm", heading "Cách chúng tôi lập danh sách"; những thứ này thuộc phần C. Viết như bài tư vấn, không như bản tổng hợp nguồn: không "trang ghi", "theo trang", "trang không ghi", "hãng chưa công bố", không lặp động từ báo nguồn; tên hãng làm chủ thể chỉ ở giá, bảo hành, chứng nhận; đoạn mỗi model nói điểm khác biệt, hợp đâu, vì sao, không liệt kê khô hay vế "nên hợp..." rập khuôn (7.1, chốt 10/12 và 11/12/2026) | NS |

## 6. Cấu trúc và SEO (cau_truc, 15 điểm)

| Mã | Kiểm tra | Mức |
|---|---|---|
| S1 | Heading khớp outline đã chốt: đủ, đúng thứ tự, đúng cấp, đúng chữ (1) | BB (lệch ở FAQ: NS) |
| S2 | Một H1 dài 55-65 ký tự, không nhảy cấp, không H5, H6, H4 chỉ khi H3 có từ 2 ý con, heading cụ thể (7) | Theo script |
| S3 | Từ khóa chính ở SEO title, H1, câu đầu sapo, 100 chữ đầu, ít nhất một H2, meta (phần đầu), slug, kết bài; từ khóa phụ tối đa 5, đặt tự nhiên (7) | Thiếu ở title, H1, câu đầu sapo, 100 chữ đầu, phần đầu meta BB; còn lại NS |
| S4 | SEO title 55-65 ký tự; meta 150-155 ký tự, từ khóa không lặp quá 2 lần, trả lời theo 5W1H hợp intent, có từ gợi hành động; slug không dấu, 3-6 từ, không năm; excerpt dưới 200, không trùng meta; tag 3-5 (7) | Theo script |
| S5 | Link nội bộ 3-5 (1-3 về danh mục), link ngoài 0-3 tới nguồn có thẩm quyền; anchor mô tả đúng trang đích, đặt trong câu có ngữ cảnh; một URL một lần; không link 404; URL chưa kiểm tra dùng `[LINK: ...]` (7) | BB |
| S6 | Bảng dùng khi so sánh từ 3 tiêu chí, tối đa 5 cột, hàng xếp theo thứ tự dễ đọc (6) | NS |
| S7 | Ảnh `[ẢNH: nội dung ảnh \| alt \| tên file]`, alt dưới 125 ký tự (ưu tiên có từ khóa phụ khi khớp nội dung ảnh), tên file không trùng slug, mô tả khớp đoạn chứa ảnh; nội dung, alt, tên file chỉ nói điều ảnh nhìn thấy được, không ghi "lắp đúng cách", "đạt chuẩn", vật liệu (Knowledge 9.5, chốt 02/12/2026). Số lượng: H2 không có H3 có 1 ảnh, mỗi H3 ưu tiên 1 ảnh (trừ FAQ, kết bài, mục có ảnh người dùng đã loại bỏ: `loai_bo` trong `anh/<bài>/anh.json`). Vị trí: ảnh hướng dẫn, giải thích ở trên hoặc cạnh đoạn mô tả; ảnh minh họa, chứng minh kết quả sau đoạn nội dung (4, 7). Chỗ ảnh phải là ảnh thật được (sản phẩm, cảnh lắp đặt) hoặc sơ đồ, bảng; không có chỗ ảnh "trang kết quả Google", danh sách nguồn; ảnh đầu bài không phải bảng, sơ đồ (Knowledge 9.5, chốt 01/12/2026) | Thiếu alt, trùng slug BB; còn lại NS |
| S8 | FAQ 3-5 câu, là H2 cuối bài, sau kết bài (chốt 07/12/2026), chỉ hỏi điều thân bài chưa trả lời, mỗi câu trả lời 40-80 từ, trả lời thẳng ở câu đầu, không lặp thân bài (7) | NS |
| S9 | Kết bài đặt ngay trước FAQ (chốt 07/12/2026): lời khuyên chính gói trong 1-2 câu ở đầu kết bài, rồi tóm tắt, đánh giá cả bài, khuyến nghị theo từng trường hợp; ưu tiên có từ khóa chính (thiếu thì trừ ở S3, không trừ lại ở đây); được mở bằng "Tóm lại", "Nhìn chung" (chốt 08/12/2026), không chép nguyên câu thân bài, không mâu thuẫn thân bài (4) | NS |
| S10 | Phần C đủ: placeholder kèm vị trí, nguồn (URL, ngày), link chưa xác minh, đề xuất link từ bài cũ, ảnh, schema, chênh lệch trên website, điểm cần người dùng quyết; bài viết lại có ý bài gốc đã bỏ và lý do (7) | Placeholder phần B thiếu ở C: BB; thiếu mục khác: NS |
| S11 | Phần B không quá 5 chỗ `[CẦN BỔ SUNG]`. Quá thì hook chặn đăng nháp: gom danh sách dữ liệu cần bổ sung | 2b |
| S12 | Mỗi H2 (trừ FAQ, kết bài) có câu kết chốt ý và gợi ra câu hỏi H2 sau trả lời, có thông tin, không phải câu dẫn rỗng (4) | NS |

## Ghi checklist vào báo cáo

Đặt ngay sau bảng điểm, mỗi tiêu chí một dòng, chỉ liệt kê mã mục chưa đạt (chi tiết nằm ở mục 1, 2, 2b):

```
## Checklist (mục đạt / mục áp dụng)
- Intent: 5/5
- Dữ liệu: 9/10, chưa đạt D4
- EEAT: 3/4, chưa đạt E2; chưa kiểm tra E3
- Thương hiệu: 7/7 (T4, T9 không áp dụng)
- Giọng văn: 6/7, chưa đạt G2
- Cấu trúc và SEO: 11/11
```

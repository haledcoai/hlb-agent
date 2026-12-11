<!-- Lưu 2026-12-11T11:06; lý do: Chỉ đổi định dạng heading thành 'H2: Tên' để script đọc được, không đổi chữ outline người dùng duyệt 11/12/2026. Sửa outline đã chốt thì lưu lại bằng tools/nghien_cuu.py luu-outline --ly-do -->

Lưu ý: bản cập nhật bài 2229 (giữ URL https://denlednhaxuongcaocap.com/tu-van/den-led-highbay-la-gi/, id_bai_cu 2229). Bài 1378 không đụng. Phần Giữ/Bỏ ở serp_bao_cao.md mục 6.

**1. Loại bài:** Kiến thức (khái niệm, cấu tạo, phân loại kèm hướng dẫn chọn theo độ cao lắp). Intent tìm hiểu.

**2. Phân tích bài đang xếp hạng:**
- Ý bắt buộc: định nghĩa (trần cao từ khoảng 6 m, công suất lớn); ứng dụng (xưởng, kho); so với đèn cao áp metal halide, natri (độ sáng, điện năng, bật sáng tức thì); phân loại (UFO, chóa, chip SMD hoặc COB); cấu tạo (có ở bài gốc 2229).
- Góc khác biệt: (1) bảng chọn highbay hay lowbay và công suất theo độ cao lắp, kèm ví dụ tính số đèn, ghi MF; (2) lỗi hay gặp khi chọn highbay theo môi trường xưởng (bụi, nóng, ẩm, kho lạnh).

**3. Từ khóa phụ:**
- Giữ trong bài: `đèn led highbay`, `đèn highbay và lowbay`, `đèn highbay nhà xưởng`.
- Tách bài riêng: `đèn highbay 100w`, `150w`, `200w` (danh mục công suất đã có); `đèn highbay philips`, `đèn highbay rạng đông` (theo hãng).
- Bỏ: `đèn highbay 50w` (hợp lowbay).

**4. Outline:**
H1: Đèn highbay là gì? Cấu tạo, phân loại và cách chọn theo độ cao (62 ký tự)
SEO title: Đèn highbay là gì? Cấu tạo, phân loại, cách chọn đèn | HLB (58 ký tự)

- H2: Đèn highbay là gì
  - Ghi chú: định nghĩa, ngưỡng trần cao từ khoảng 6 m, nơi dùng (xưởng, kho). Giải thích lm/W, Ra, IP ở lần dùng đầu (giữ ý bài gốc mục 1, 6).
- H2: Cấu tạo đèn highbay LED
  - Ghi chú: giữ bài gốc mục 2, gọn.
  - H3: Chip LED SMD và COB
    - Ghi chú: khác nhau, nơi hợp.
  - H3: Bộ nguồn (driver)
    - Ghi chú: vai trò, PF, nguồn lưới 220V.
  - H3: Chóa, thấu kính và góc chiếu
    - Ghi chú: góc 60, 90, 120 độ ảnh hưởng thế nào khi trần cao.
  - H3: Tản nhiệt và móc treo
    - Ghi chú: vai trò, lưu ý an toàn treo (giải thích an toàn một lần ở đây).
- H2: Đèn highbay khác đèn cao áp ở điểm nào
  - Ghi chú: bảng so sánh (cách phát sáng, khởi động, điện năng kèm mốc, thay thế tương đương); ưu điểm LED gộp vào đây, không lập mục ưu điểm riêng.
- H2: Đèn highbay khác đèn lowbay ở điểm nào
  - Ghi chú: độ cao lắp, công suất, góc chiếu, nơi dùng, bảng gọn, sửa số liệu mâu thuẫn của bài gốc.
- H2: Các loại đèn highbay thường gặp
  - Ghi chú: theo dạng thân (UFO, chóa, hộp thả, tuyến tính), kèm nơi hợp.
- H2: Chọn đèn highbay theo độ cao lắp
  - Ghi chú: bảng công suất và góc chiếu theo cao trần (từ trang sản phẩm HLB), ví dụ tính số đèn cho một xưởng, ghi MF.
- H2: Chọn đèn highbay theo môi trường xưởng
  - Ghi chú: bụi, nóng, ẩm, kho lạnh cần IP và tản nhiệt gì; MF 0,8 / 0,7 / 0,6. Không lặp bảng độ cao.
- H2: Lỗi hay gặp khi chọn và lắp đèn highbay
  - Ghi chú: chỉ lỗi chưa nói ở trên (chọn theo công suất mà bỏ qua quang thông và Ra, lắp sai khoảng cách tạo vùng tối, nguồn không hợp).
- H2: Mua đèn highbay tại HLB
  - Ghi chú: HLB phân phối nhiều thương hiệu, tư vấn theo bản vẽ; CTA cuối mục.
- H2: Câu hỏi thường gặp
  - Ghi chú: chỉ câu thân bài chưa trả lời, ví dụ "Đèn highbay có dùng ngoài trời được không?", "Thay đèn cao áp bằng highbay LED có cần đổi dây không?", "Một đèn highbay phủ được bao nhiêu m2?" (dẫn ngắn bảng độ cao).

**5. Dữ liệu cần dùng:** công suất, quang thông, Ra, IP, góc mở, cao lắp khuyến nghị lấy từ trang sản phẩm HLB đã mở (`loc_san_pham.py` tìm model; ví dụ https://denlednhaxuongcaocap.com/den-led-nha-xuong-100w/, /den-led-nha-xuong-150w/, /den-led-nha-xuong-200w/). IP theo IEC 60529, MF theo Knowledge 8.2. Mốc tiết kiệm điện so với cao áp chỉ dùng kèm mốc so sánh (Knowledge mục 5). Không dùng số của bài đối thủ. Không bảng giá.

**6. Câu hỏi cho người dùng:** Không có. Ghi chú sau bài: 1378 cùng nhắm "đèn highbay là gì", nên đổi từ khóa hoặc 301 về 2229 sau khi 2229 cập nhật xong.

**7. Gợi ý link:**
- Nội bộ: /den-led-nha-xuong-100w/ (anchor "đèn LED nhà xưởng 100W", mục chọn theo độ cao); /den-led-nha-xuong-150w/ và /den-led-nha-xuong-200w/ (cùng mục); https://denlednhaxuongcaocap.com/tu-van/cach-chon-den-led-nha-xuong/ (anchor "cách chọn đèn LED nhà xưởng", mục môi trường); bài 3821 https://denlednhaxuongcaocap.com/tu-van/den-led-highbay-chong-chay-no/ (anchor "đèn LED highbay chống cháy nổ", chỉ trỏ ở FAQ ngoài trời hoặc mục môi trường; HLB không bán loại này).
- Ngoài: 0.
- Từ bài cũ về bài này: 3814 https://denlednhaxuongcaocap.com/tu-van/den-highbay-bong-led-100w/ (câu "đèn highbay là gì và khác lowbay ra sao", anchor "đèn highbay là gì"); 5296 /tu-van/den-led-highbay-60w/ (anchor "đèn highbay là gì"); 2621 /tu-van/den-led-nha-xuong-philips/ (anchor "đèn highbay là gì"); 8514 (anchor "đèn highbay là gì", ở bước chọn loại đèn). URL không đổi nên link cũ trỏ 2229 vẫn chạy.

**8. CTA:** Gửi diện tích, chiều cao trần và loại xưởng cho HLB để nhận gợi ý công suất, số bộ đèn và báo giá theo model đang có (HLB phân phối nhiều thương hiệu). Đặt trước FAQ.

**9. Chủ đề nên viết bài riêng:** đèn highbay 100W, 150W, 200W (danh mục công suất đã có); đèn highbay theo hãng (Rạng Đông; Philips đã có 2621, 5858); đổi từ khóa cho bài 1378.

"""Ghi lai anh.json cho 14 anh sau khi lam lai theo quy tac 02/12/2026 (goi tools/tao_anh.py ghi).
Giu nguon, url_nguon, tac_gia, kieu, ghi_chu, anh dai dien tu anh.json hien tai.
Chay: python anh/Bai_den-led-chong-chay-no-50w/ghi_lai_quy_tac_02_12.py
"""
import json
import os
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BAI = "bai_viet/Bai_den-led-chong-chay-no-50w.md"
TM = "anh/Bai_den-led-chong-chay-no-50w"
CU = {a["ten"]: a for a in json.load(open(os.path.join(ROOT, TM, "anh.json"), encoding="utf-8"))["anh"]}
HOD_MOI = "den-chong-chay-no-hodiled-ho-cnexp-50-than-tron-vo-cam.jpg"

# Hodiled: anh khong doi, chi doi ten file
hod_cu = os.path.join(ROOT, TM, "den-chong-chay-no-hodiled-ho-cnexp-50-than-mang-chup-pc.jpg")
if os.path.isfile(hod_cu):
    shutil.move(hod_cu, os.path.join(ROOT, TM, HOD_MOI))

# ten trong bai -> (file thuc, alt, chu thich, mo ta media, ghi chu duoi anh, ly do doi ten, them vao ghi chu noi bo)
DS = [
    ("nhan-den-chong-no-ky-hieu-ex-ip-chu-thich-tung-phan-50w.jpg", None,
     "Sơ đồ đọc nhãn Ex d IIB T6 Gb và cấp IP66, mỗi ký hiệu có số chú giải từ 1 đến 6",
     "Sáu ô ký hiệu Ex, d, IIB, T6, Gb và IP66 đánh số 1-6, bên dưới là lời giải nghĩa từng phần; IP66 chỉ nói về bụi và nước.",
     "Sơ đồ sáu ô ký hiệu Ex, d, IIB, T6, Gb, IP66 và danh sách giải nghĩa từ 1 đến 6.",
     "Ví dụ ký hiệu theo nhãn ghi trên trang HALEDCO HLEP4-50W. Đây là sơ đồ ký hiệu, không phải ảnh nhãn thật; nhãn của lô hàng lấy theo giấy chứng nhận.",
     "", "Làm lại 02/12/2026: bỏ phụ đề và chân trang trong ảnh, chuyển sang ghi chú dưới ảnh."),
    ("so-do-bo-tri-6-den-chong-no-50w-kho-8x12m.jpg", None,
     "Sơ đồ bố trí 6 đèn chống cháy nổ 50W xếp 2 hàng x 3 đèn trong kho 8 x 12 m",
     "Sáu đèn 50W xếp 2 hàng x 3 đèn trong kho 8 x 12 m, các đèn cách nhau khoảng 4 m; bài tính được 5 đèn nhưng chọn 6 đèn để xếp lưới đều.",
     "Sơ đồ mặt bằng kho 8 x 12 m có sáu đèn xếp 2 hàng x 3 đèn, mũi tên chỉ khoảng cách khoảng 4 m.",
     "Số đèn là ước lượng, cần mô phỏng bằng DIALux theo mặt bằng thực tế.",
     "", "Làm lại 02/12/2026: bỏ phụ đề và chân trang trong ảnh."),
    ("bang-so-sanh-so-den-chong-no-40w-50w-100w-kho-8x12m.jpg", None,
     "Bảng so sánh số đèn chống cháy nổ 40W, 50W và 100W cho kho 8 x 12 m ở 200 lux",
     "Kho 8 x 12 m ở 200 lux cần 6 đèn 40W, 5 đèn 50W hoặc 3 đèn 100W, kèm quang thông một đèn và tổng công suất.",
     "Bảng ba cột 40W, 50W, 100W gồm quang thông một đèn (5.200, 6.500, 13.000 lm), số đèn (6, 5, 3) và tổng công suất (240W, 250W, 300W).",
     "Ước tính với hệ số sử dụng UF = 0,8, hệ số bảo trì MF = 0,8, độ rọi trung bình 200 lux; cần tính bằng DIALux theo mặt bằng thực tế.",
     "", "Làm lại 02/12/2026: bỏ phụ đề và chân trang trong ảnh."),
    ("bang-so-sanh-bay-den-chong-no-50w-theo-quang-thong-ip-ex.jpg", None,
     "Bảng so sánh bảy đèn LED chống cháy nổ 50W theo dạng đèn, quang thông, IP và ký hiệu Ex",
     "Bảng gom dạng đèn, quang thông, cấp IP và ký hiệu Ex của bảy model.",
     "Bảng bảy đèn chống cháy nổ 50W: Hodiled HO-CNEXP-50, Duhal DCN2050, Hasoco BAT95R1-50, Zalaa ZXCC-Buld-E27, Lizuvi BAT95T, Duhal DCN0502, HALEDCO HLEP4-50W, theo dạng đèn, quang thông, cấp IP và ký hiệu Ex.",
     "Số liệu theo trang nguồn mở ngày 02/12/2026. Số của dòng Zalaa và BAT95T là số chung cả dòng, không phải riêng bản 50W.",
     "", "Ghi lại 02/12/2026: chú thích chỉ tả bảng, lưu ý chuyển sang ghi chú dưới ảnh."),
    ("dau-cap-chong-no-lap-kin-dung-cach-tren-den-50w.jpg", "dau-cap-dong-tren-den-chong-no-tron-hasoco.jpg",
     "Đèn chống nổ tròn Hasoco màu vàng và ảnh phóng to đầu cáp đồng nối dây dẫn vào thân đèn",
     "Ảnh bên trái là đèn chống nổ tròn của Hasoco nhìn toàn thân, ảnh bên phải phóng to đầu cáp đồng nơi dây dẫn vào thân đèn.",
     "Ghép hai ô: đèn chống nổ tròn thân vàng có cánh tản nhiệt, giá chữ U và dây dẫn đen; ô phóng to cho thấy đầu cáp đồng, dây dẫn và một phần giá treo.",
     "Ảnh lấy từ trang Hasoco, ô phóng to là một phần của chính ảnh đèn bên trái. Ảnh chỉ cho thấy đầu cáp, không chứng minh đầu cáp đã lắp đúng chuẩn.",
     "Tên gợi ý trong bài là lap-kin-dung-cach, khẳng định đầu cáp lắp kín đúng cách; ảnh chỉ cho thấy đầu cáp đồng trên đèn tròn Hasoco, không chứng minh lắp kín hay đúng chuẩn.",
     "Làm lại 02/12/2026: bỏ hai dòng chữ dưới ô, đổi tên file theo ảnh."),
    ("ba-dang-den-chong-no-50w-tron-treo-tran-pha-bulb-e27.jpg", None,
     "Ba đèn chống cháy nổ đặt cạnh nhau: đèn tròn vàng, đèn pha vuông vàng và ba chụp xanh có lưới thép",
     "Từ trái sang phải: đèn tròn treo trần HALEDCO HLEP4-50W, đèn pha Duhal và bulb E27 Zalaa trong chụp.",
     "Ghép ba ô cạnh nhau: highbay tròn thân vàng có cánh tản nhiệt, đèn pha vuông thân vàng mặt phẳng có nhiều chip LED và ba chụp màu xanh có lưới thép.",
     "Ảnh Zalaa là ảnh chung cả dòng ba cỡ, không riêng bản 50W. Ảnh đèn pha lấy trên trang Duhal, chưa xác nhận đúng mã DCN2050.",
     "", "Làm lại 02/12/2026: bỏ nhãn dưới ô, tên model và thứ tự ghi ở chú thích."),
    ("den-chong-chay-no-hodiled-ho-cnexp-50-than-mang-chup-pc.jpg", HOD_MOI,
     "Đèn chống cháy nổ Hodiled HO-CNEXP-50 vỏ màu cam, mặt tròn có cánh tản nhiệt",
     "Hodiled HO-CNEXP-50: thân tròn màu cam, cánh tản nhiệt quanh mặt đèn, chip LED ở giữa và hộp đấu nối phía sau.",
     "Đèn chống cháy nổ Hodiled HO-CNEXP-50 nhìn nghiêng: thân tròn màu cam, cánh tản nhiệt quanh mặt đèn, chip LED ở giữa, hộp đấu nối phía sau.",
     "",
     "Tên gợi ý trong bài có than-mang-chup-pc theo trang nguồn (ghi thân máng, chụp nhựa PC); ảnh cho thấy thân tròn có cánh tản nhiệt, không thấy dạng máng hay chụp PC.",
     "Trang nguồn ghi thân máng và chụp nhựa PC, ảnh trên trang cho thấy dạng tròn. Đổi tên file 02/12/2026, ảnh không đổi."),
    ("anh-ghep-cac-mau-den-led-chong-chay-no-50w-pha-tron-bulb.jpg", None,
     "Bảy mẫu đèn LED chống cháy nổ 50W gồm đèn tròn, đèn pha và bulb E27 trong chụp",
     "Bảy mẫu đèn trong bài, từ trái sang phải, hàng trên xuống: Hodiled HO-CNEXP-50, Duhal DCN2050, Hasoco BAT95R1-50, bulb E27 Zalaa, Lizuvi BAT95T, Duhal DCN0502 và HALEDCO HLEP4-50W.",
     "Ảnh ghép bảy ô, ba ô mỗi hàng: hàng trên là đèn tròn thân cam có hộp đấu nối phía sau, đèn pha vuông thân vàng và đèn tròn thân vàng có giá chữ U; hàng giữa là ba chụp xanh có lưới thép, đèn pha vuông thân vàng khắc chữ Exdemb IIC T4 và đèn tròn thân vàng treo giá chữ U; hàng dưới là highbay tròn thân vàng có cánh tản nhiệt.",
     "", "", "Ghi lại 02/12/2026: mô tả Media đúng bảy ô, bỏ câu quy trình."),
    ("den-pha-chong-no-duhal-dcn2050-hop-kim-nhom-kinh-cuong-luc.jpg", None,
     "Đèn pha chống nổ Duhal thân vàng, mặt phẳng có nhiều chip LED, khối tản nhiệt phía sau",
     "Đèn pha vuông thân vàng trong ảnh trên trang Duhal: khung viền có vít, mặt phẳng phủ nhiều chip LED, khối tản nhiệt phía sau.",
     "Đèn pha vuông thân vàng nhìn nghiêng: khung viền có vít bắt quanh, mặt phẳng phủ nhiều chip LED, khối tản nhiệt phía sau và dây dẫn đen.",
     "Ảnh trên trang Duhal của đèn pha chống nổ 50W (trang ghi mã FCN0501), chưa xác nhận là đúng bản DCN2050.",
     "", "Làm lại 02/12/2026: bỏ nhãn tên model trong ảnh; chú thích bỏ 'chỉnh hướng được trên giá' vì ảnh không thấy giá. Vật liệu hợp kim nhôm, kính cường lực theo trang Duhal nên giữ tên file."),
    ("den-chong-chay-no-hasoco-bat95r1-50-than-tron-kinh-bao-ve.jpg", "den-chong-chay-no-hasoco-bat95r1-50-than-tron-chup-ban-cau.jpg",
     "Đèn chống cháy nổ Hasoco thân tròn màu vàng có cánh tản nhiệt, giá treo chữ U và đầu cáp đồng",
     "Đèn chống nổ tròn của Hasoco trong ảnh trên trang: thân vàng có cánh tản nhiệt, chụp bán cầu phía dưới, giá treo và đầu cáp đồng.",
     "Đèn chống cháy nổ thân tròn màu vàng nhìn nghiêng: cánh tản nhiệt quanh thân, chụp bán cầu phía dưới, giá treo chữ U, đầu cáp đồng và dây dẫn đen phía trên.",
     "Trang Hasoco ghi ảnh này là ảnh minh họa đèn 40W; kiểu dáng cùng dòng, chưa xác nhận đúng bản BAT95R1-50.",
     "Tên gợi ý trong bài có kinh-bao-ve (nói chất liệu kính); ảnh chỉ thấy chụp bán cầu trong, không xác định được là kính. Đổi theo hình dạng thấy được.",
     "Làm lại 02/12/2026: bỏ nhãn tên model trong ảnh, đổi tên file."),
    ("bong-bulb-led-e27-zalaa-trong-chup-thep-kinh-chong-no.jpg", None,
     "Ba chụp chống nổ màu xanh lá, kính trong và lưới thép bao quanh, ba cỡ khác nhau, dùng cho bóng E27 của Zalaa",
     "Dòng bulb E27 của Zalaa: ba chụp thân xanh lá, kính trong và lưới thép bảo vệ, xếp theo ba cỡ.",
     "Ba chụp chống nổ thân xanh lá xếp cạnh nhau trên nền xám, to dần từ phải sang trái; mỗi chụp có kính trong ở dưới và lưới thép trắng bao quanh.",
     "Ảnh chung cả dòng ba cỡ của trang Zalaa, không riêng bản 50W; bóng nằm trong chụp nên không thấy rõ.",
     "", "Làm lại 02/12/2026: bỏ nhãn trong ảnh. Trang Zalaa ghi lồng thép, kính cường lực nên giữ tên file."),
    ("den-pha-chong-chay-no-bat95t-than-hop-kim-nhom-mat-kinh.jpg", "den-pha-chong-chay-no-bat95t-than-hop-kim-nhom-khung-vuong.jpg",
     "Đèn pha chống cháy nổ BAT95T thân vàng, mặt có nhiều ô chip LED, khung khắc chữ Exdemb IIC T4",
     "Đèn pha BAT95T của Lizuvi trong ảnh trên trang: khung vàng vuông, mặt đèn có hàng chip LED và giá chỉnh góc phía sau.",
     "Đèn pha vuông thân vàng nhìn nghiêng, khung khắc chữ Exdemb IIC T4, mặt đèn có nhiều ô chip LED, giá chữ L phía sau để chỉnh góc.",
     "Chữ khắc trên khung trong ảnh là Exdemb IIC T4; thông số trên trang Lizuvi ghi Ex demb IIC T6 Gb.",
     "Tên gợi ý trong bài có mat-kinh (nói mặt kính); ảnh không phân biệt được kính. Giữ hop-kim-nhom vì trang Lizuvi ghi hợp kim nhôm, đổi mat-kinh thành khung-vuong theo hình dạng thấy được.",
     "Làm lại 02/12/2026: bỏ nhãn tên model trong ảnh, đổi tên file."),
    ("den-cong-nghiep-chong-no-duhal-dcn0502-than-hop-kim-nhom.jpg", None,
     "Đèn công nghiệp chống nổ Duhal DCN0502 thân tròn màu vàng treo trên giá chữ U, mặt đèn phẳng",
     "Duhal DCN0502 trên trang sản phẩm: đèn tròn thân vàng treo bằng giá chữ U, mặt đèn phẳng có chip LED, dây dẫn đi lên từ giá.",
     "Đèn tròn thân vàng nhìn nghiêng từ dưới: cánh tản nhiệt phía trên, viền có vít, mặt đèn phẳng có chip LED, giá chữ U và dây dẫn đen.",
     "", "", "Làm lại 02/12/2026: bỏ nhãn tên model trong ảnh. Trang duhalmall ghi vỏ hợp kim nhôm nên giữ tên file."),
    ("den-highbay-tron-chong-chay-no-haledco-hlep4-50w-than-duc.jpg", None,
     "Đèn highbay tròn chống cháy nổ HALEDCO HLEP4-50W thân vàng có cánh tản nhiệt",
     "HALEDCO HLEP4-50W là highbay tròn thân vàng, cánh tản nhiệt quanh thân và mặt dưới mờ.",
     "Highbay tròn thân vàng nhìn nghiêng từ dưới: thân có cánh tản nhiệt, đầu đèn nhỏ phía trên, mặt dưới mờ, vài vít quanh viền.",
     "", "", "Làm lại 02/12/2026: bỏ nhãn tên model trong ảnh. Trang HALEDCO ghi thân đúc liền khối hợp kim nhôm nên giữ tên file."),
]

loi = 0
for ten, moi, alt, ct, mt, duoi, lydo, them in DS:
    c = CU[ten]
    file = TM + "/" + (moi or ten)
    cmd = [sys.executable, "tools/tao_anh.py", "ghi", BAI, "--ten", ten, "--file", file, "--nguon", c["nguon"],
           "--alt", alt, "--chu-thich", ct, "--mo-ta-media", mt,
           "--ghi-chu", (c["ghi_chu"] + " " + them).strip()]
    if duoi:
        cmd += ["--ghi-chu-duoi-anh", duoi]
    if lydo:
        cmd += ["--ly-do-doi-ten", lydo]
    if c.get("kieu"):
        cmd += ["--kieu", c["kieu"]]
    if c.get("url_nguon"):
        cmd += ["--url-nguon", c["url_nguon"]]
    if c.get("tac_gia"):
        cmd += ["--tac-gia", c["tac_gia"]]
    if c.get("dai_dien"):
        cmd += ["--dai-dien"]
    r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
    print(("OK  " if r.returncode == 0 else "LOI ") + ten, (r.stdout + r.stderr).strip()[-300:])
    loi += r.returncode != 0
sys.exit(1 if loi else 0)

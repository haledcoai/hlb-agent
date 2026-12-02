"""Ve lai bang so sanh 7 den khong ghi ten model trong anh (nguoi dung chot 02/12/2026).
Cot dau la so thu tu khop H3 "Top 7" trong bai; ten model ghi o chu thich.
Chay: python anh/Bai_den-led-chong-chay-no-50w/bang_khong_ten_model.py"""
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import mau_anh as m  # noqa: E402

TM = os.path.dirname(os.path.abspath(__file__))
m.luu(m.bang_so_sanh(
    ["Mẫu", "Dạng đèn", "Quang thông", "Cấp IP", "Ký hiệu Ex trên trang"],
    [["Mẫu 1", "Máng, chụp nhựa PC", "5.000 lm", "IP65", "Trang không nêu"],
     ["Mẫu 2", "Đèn pha", "5.500 lm", "IP65", "Trang không nêu"],
     ["Mẫu 3", "Trang không nêu rõ", "6.500 lm", "IP66", "Ex d emb IIC T6 Gb"],
     ["Mẫu 4", "Bulb E27 trong chụp", "Số chung cả dòng", "IP54-IP65 (cả dòng)", "Exd IIC T6 Gb (cả dòng)"],
     ["Mẫu 5", "Đèn pha", "6.500-32.500 lm (cả dải)", "IP66", "Ex demb IIC T6 Gb"],
     ["Mẫu 6", "Đèn công nghiệp", "5.000 lm", "IP65", "Trang không nêu"],
     ["Mẫu 7", "Highbay tròn", "6.500 lm", "IP66", "Ex d IIB T6 Gb"]],
    "So sánh 7 đèn LED chống cháy nổ 50W", cot_dau_rong=0.16),
    TM, "bang-so-sanh-bay-den-chong-no-50w-theo-quang-thong-ip-ex.jpg")

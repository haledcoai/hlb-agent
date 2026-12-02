"""Lam lai 3 anh theo yeu cau 02/12/2026: khong chu ghi chu/logo/nhan trong anh. Chay: python anh/Bai_den-led-chong-chay-no-50w/lam_lai_3_anh.py"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ghep_anh_that as g  # noqa: E402
from PIL import Image  # noqa: E402

m, TM, P = g.m, g.TM, g.P

# Hodiled: cat bo PHILIPS (tren) va logo HODILED (duoi), chi giu than den
Image.open(P("ho_2.jpg")).convert("RGB").crop((50, 55, 290, 295)).save(g.HO, quality=95)

ds = [g.HO, g.DU, g.HA, g.ZA, g.LI, g.DM, g.HL]
m.luu(m.luoi_san_pham(ds, khung=True), TM, "anh-ghep-cac-mau-den-led-chong-chay-no-50w-pha-tron-bulb.jpg")

# anh don Hodiled khong nhan
fig = m.hinh(4.4)
ax, h = m._truc_nen(fig)
im = m._cat_vien_trang(m._lam_trang_nen(m._doc_anh(g.HO)), 0.03)
m._dat_anh(fig, im, 0.3, 0.3, m.RONG_IN - 0.6, h - 0.6, vua=True)
m.luu(fig, TM, "den-chong-chay-no-hodiled-ho-cnexp-50-than-mang-chup-pc.jpg")

m.luu(m.bang_so_sanh(
    ["Model", "Dạng đèn", "Quang thông", "Cấp IP", "Ký hiệu Ex trên trang"],
    [["Hodiled HO-CNEXP-50", "Máng, chụp nhựa PC", "5.000 lm", "IP65", "Trang không nêu"],
     ["Duhal DCN2050", "Đèn pha", "5.500 lm", "IP65", "Trang không nêu"],
     ["Hasoco BAT95R1-50", "Trang không nêu rõ", "6.500 lm", "IP66", "Ex d emb IIC T6 Gb"],
     ["Zalaa ZXCC-Buld-E27", "Bulb E27 trong chụp", "Số chung cả dòng", "IP54-IP65 (cả dòng)", "Exd IIC T6 Gb (cả dòng)"],
     ["Lizuvi BAT95T", "Đèn pha", "6.500-32.500 lm (cả dải)", "IP66", "Ex demb IIC T6 Gb"],
     ["Duhal DCN0502", "Đèn công nghiệp", "5.000 lm", "IP65", "Trang không nêu"],
     ["HALEDCO HLEP4-50W", "Highbay tròn", "6.500 lm", "IP66", "Ex d IIB T6 Gb"]],
    "So sánh 7 đèn LED chống cháy nổ 50W", cot_dau_rong=0.24),
    TM, "bang-so-sanh-bay-den-chong-no-50w-theo-quang-thong-ip-ex.jpg")

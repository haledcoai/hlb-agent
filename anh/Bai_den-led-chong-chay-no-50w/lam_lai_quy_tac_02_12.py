"""Lam lai anh theo quy tac 02/12/2026 (khong phu de, chan trang, nhan o, chu thich o trong anh).
Anh goc tai vao _goc/ (xem url_nguon trong anh.json): ha1 (Hasoco), du (Duhal DCN2050), za1 (Zalaa),
li1 (Lizuvi), dm (duhalmall), hl1 (HALEDCO). Chay: python anh/Bai_den-led-chong-chay-no-50w/lam_lai_quy_tac_02_12.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ghep_anh_that as g  # noqa: E402
from matplotlib.patches import Circle, FancyBboxPatch, Rectangle  # noqa: E402
from PIL import Image  # noqa: E402

m, TM, P = g.m, g.TM, g.P
HA, DU, ZA, LI, HL, DM = P("ha1.jpg"), P("du.png"), P("za1.jpg"), P("li1.jpg"), P("hl1.jpg"), P("dm.png")


def mot_sp(anh, cao, ten):
    """Anh san pham don, khong nhan."""
    fig = m.hinh(cao)
    ax, h = m._truc_nen(fig)
    im = m._cat_vien_trang(m._lam_trang_nen(m._doc_anh(anh)), 0.03)
    m._dat_anh(fig, im, 0.3, 0.3, m.RONG_IN - 0.6, h - 0.6, vua=True)
    m.luu(fig, TM, ten)


def dau_cap(ten):
    """Ghep 2 o: toan than den Hasoco va phong to dau cap, khong chu trong anh."""
    fig = m.hinh(4.1)
    ax, h = m._truc_nen(fig)
    im = Image.open(HA).convert("RGB")
    zoom = im.crop((300, 15, 540, 150))
    rong_l = 3.3
    m._dat_anh(fig, m._cat_vien_trang(m._lam_trang_nen(im), 0.03), 0.3, 0.3, rong_l, h - 0.6, vua=True)
    x2 = 0.3 + rong_l + 0.3
    rong_r = m.RONG_IN - 0.3 - x2
    ax.add_patch(FancyBboxPatch((x2, 0.3), rong_r, h - 0.6, boxstyle="round,pad=0,rounding_size=0.06",
                                fc="white", ec=m.NAVY, lw=1.4))
    m._dat_anh(fig, zoom, x2 + 0.08, 0.38, rong_r - 0.16, h - 0.76, vua=True)
    m.luu(fig, TM, ten)


def nhan_ex(ten):
    fig = m.hinh(5.0)
    ax, _ = m._truc_nen(fig)
    parts = ["Ex", "d", "IIB", "T6", "Gb"]
    rong = [0.85, 0.7, 1.05, 0.9, 0.9]
    gap = 0.1
    ip_w = 1.15
    tong = sum(rong) + gap * 4 + 0.45 + ip_w
    x = (m.RONG_IN - tong) / 2
    for i, (t, w) in enumerate(zip(parts, rong)):
        ax.add_patch(Rectangle((x, 3.3), w, 0.65, fc="white", ec=m.NAVY, lw=1.5))
        ax.text(x + w / 2, 3.625, t, ha="center", va="center", fontsize=15, weight="bold", color=m.NAVY)
        ax.add_patch(Circle((x + w / 2, 3.05), 0.15, fc=m.AMBER, ec="none"))
        ax.text(x + w / 2, 3.05, str(i + 1), ha="center", va="center", fontsize=10.5, weight="bold", color=m.NAVY)
        x += w + gap
    x += 0.35
    ax.add_patch(Rectangle((x, 3.3), ip_w, 0.65, fc="white", ec=m.GRAY, lw=1.5))
    ax.text(x + ip_w / 2, 3.625, "IP66", ha="center", va="center", fontsize=15, weight="bold", color=m.GRAY)
    ax.add_patch(Circle((x + ip_w / 2, 3.05), 0.15, fc=m.AMBER, ec="none"))
    ax.text(x + ip_w / 2, 3.05, "6", ha="center", va="center", fontsize=10.5, weight="bold", color=m.NAVY)
    dong = [
        "1. Ex: thiết bị dùng được trong khí quyển nổ",
        "2. d: kiểu bảo vệ, vỏ chịu nổ",
        "3. IIB: nhóm khí IIA và IIB, không gồm IIC",
        "4. T6: bề mặt đèn tối đa khoảng 85°C",
        "5. Gb: mức bảo vệ cho khu khí Zone 1 và Zone 2",
        "6. IP66: chỉ nói về bụi và nước, không nói vỏ chịu nổ",
    ]
    for i, d in enumerate(dong):
        ax.text(1.0, 2.55 - i * 0.34, d, ha="left", va="center", fontsize=12, color=m.CHU)
    m.tieu_de(fig, "Đọc nhãn Ex d IIB T6 Gb và cấp IP66 từng phần")
    m.luu(fig, TM, ten)


if __name__ == "__main__":
    nhan_ex("nhan-den-chong-no-ky-hieu-ex-ip-chu-thich-tung-phan-50w.jpg")
    m.luu(m.luoi_bo_tri(12, 8, 3, 2, "Bố trí 6 đèn 50W xếp 2 hàng x 3 đèn trong kho 8 x 12 m"),
          TM, "so-do-bo-tri-6-den-chong-no-50w-kho-8x12m.jpg")
    m.luu(m.bang_so_sanh(
        ["Công suất", "40W", "50W", "100W"],
        [["Quang thông một đèn", "5.200 lm (ước tính)", "6.500 lm (công bố)", "13.000 lm (ước tính)"],
         ["Số đèn cho kho 8 x 12 m", "6 đèn", "5 đèn", "3 đèn"],
         ["Tổng công suất", "240W", "250W", "300W"]],
        "Số đèn 40W, 50W, 100W cho kho 8 x 12 m ở 200 lux"),
        TM, "bang-so-sanh-so-den-chong-no-40w-50w-100w-kho-8x12m.jpg")
    dau_cap("dau-cap-dong-tren-den-chong-no-tron-hasoco.jpg")
    m.luu(m.luoi_san_pham([HL, DU, ZA], khung=True), TM, "ba-dang-den-chong-no-50w-tron-treo-tran-pha-bulb-e27.jpg")
    # Anh don khong nhan
    mot_sp(DU, 4.6, "den-pha-chong-no-duhal-dcn2050-hop-kim-nhom-kinh-cuong-luc.jpg")
    mot_sp(HA, 4.6, "den-chong-chay-no-hasoco-bat95r1-50-than-tron-chup-ban-cau.jpg")
    mot_sp(ZA, 4.4, "bong-bulb-led-e27-zalaa-trong-chup-thep-kinh-chong-no.jpg")
    mot_sp(LI, 4.4, "den-pha-chong-chay-no-bat95t-than-hop-kim-nhom-khung-vuong.jpg")
    mot_sp(DM, 4.6, "den-cong-nghiep-chong-no-duhal-dcn0502-than-hop-kim-nhom.jpg")
    mot_sp(HL, 4.6, "den-highbay-tron-chong-chay-no-haledco-hlep4-50w-than-duc.jpg")


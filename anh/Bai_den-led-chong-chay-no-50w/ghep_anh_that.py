"""Ghep anh san pham that (trang hang/cua hang) va ve so do cho Bai_den-led-chong-chay-no-50w.md.
Anh goc tai vao _goc/ (xem --ghi-chu trong anh.json). Khong ve san pham, khong AI.
Chay: python anh/Bai_den-led-chong-chay-no-50w/ghep_anh_that.py
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import mau_anh as m  # noqa: E402
from matplotlib.patches import Circle, FancyBboxPatch, Rectangle  # noqa: E402
from PIL import Image  # noqa: E402

TM = os.path.dirname(os.path.abspath(__file__))
G = os.path.join(TM, "_goc")
P = lambda f: os.path.join(G, f)  # noqa: E731
HO, DU, HA, ZA, LI, HL, DM = (P(f) for f in ("ho_c.jpg", "du.png", "ha1.jpg", "za1.jpg", "li1.jpg", "hl1.jpg", "dm.png"))


def chuan_bi():
    # Hodiled: bo dong chu PHILIPS o dau anh, giu logo HODILED cua hang
    Image.open(P("ho.jpg")).convert("RGB").crop((0, 48, 350, 350)).save(HO, quality=95)


def mot_sp(anh, nhan, cao, ten, cat=None):
    fig = m.hinh(cao)
    ax, h = m._truc_nen(fig)
    im = m._doc_anh(anh)
    if cat:
        im = im.crop(cat)
    im = m._cat_vien_trang(m._lam_trang_nen(im), 0.03)
    m._dat_anh(fig, im, 0.3, 0.55, m.RONG_IN - 0.6, h - 0.8, vua=True)
    m._chu_vua(ax, m.RONG_IN / 2, 0.27, nhan, m.RONG_IN - 0.6, 11, weight="bold", color=m.NAVY)
    m.luu(fig, TM, ten)


def dau_cap(ten):
    fig = m.hinh(4.1)
    ax, h = m._truc_nen(fig)
    im = Image.open(HA).convert("RGB")
    zoom = im.crop((300, 15, 540, 150))
    rong_l = 3.3
    m._dat_anh(fig, m._cat_vien_trang(m._lam_trang_nen(im), 0.03), 0.3, 0.6, rong_l, h - 0.9, vua=True)
    x2 = 0.3 + rong_l + 0.3
    rong_r = m.RONG_IN - 0.3 - x2
    ax.add_patch(FancyBboxPatch((x2, 0.6), rong_r, h - 0.9, boxstyle="round,pad=0,rounding_size=0.06",
                                fc="white", ec=m.NAVY, lw=1.4))
    m._dat_anh(fig, zoom, x2 + 0.08, 0.68, rong_r - 0.16, h - 1.06, vua=True)
    m._chu_vua(ax, 0.3 + rong_l / 2, 0.3, "Đèn chống nổ tròn của Hasoco, nhìn toàn thân", rong_l, 10.5, weight="bold", color=m.NAVY)
    m._chu_vua(ax, x2 + rong_r / 2, 0.3, "Phóng to: đầu cáp đồng và dây dẫn vào thân đèn", rong_r, 10.5, weight="bold", color=m.NAVY)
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
    m.tieu_de(fig, "Đọc nhãn Ex d IIB T6 Gb và cấp IP66 từng phần",
              "Ví dụ theo nhãn ghi trên trang HALEDCO HLEP4-50W")
    m.chan_trang(fig, "Sơ đồ ký hiệu, không phải ảnh nhãn thật. Nhãn của lô hàng lấy theo giấy chứng nhận")
    m.luu(fig, TM, ten)


if __name__ == "__main__":
    chuan_bi()
    # 1. Anh tong hop 6 mau (Lizuvi dung chung hinh dang den pha voi Duhal DCN2050 nen giu 6 o)
    ds = [HO, DU, HA, ZA, LI, DM, HL]
    nh = ["Hodiled HO-CNEXP-50", "Duhal DCN2050", "Hasoco BAT95R1-50", "Zalaa bulb E27", "Lizuvi BAT95T",
          "Duhal DCN0502", "HALEDCO HLEP4-50W"]
    m.luu(m.luoi_san_pham(ds, nh, khung=True), TM, "anh-ghep-cac-mau-den-led-chong-chay-no-50w-pha-tron-bulb.jpg")
    # 10. Ba dang den
    m.luu(m.luoi_san_pham([HL, DU, ZA], ["Đèn tròn treo trần: HALEDCO HLEP4-50W", "Đèn pha: Duhal DCN2050",
                                         "Bulb E27 trong chụp: Zalaa"], khung=True),
          TM, "ba-dang-den-chong-no-50w-tron-treo-tran-pha-bulb-e27.jpg")
    mot_sp(HO, "Hodiled HO-CNEXP-50", 4.4, "den-chong-chay-no-hodiled-ho-cnexp-50-than-mang-chup-pc.jpg")
    mot_sp(DU, "Duhal DCN2050", 4.6, "den-pha-chong-no-duhal-dcn2050-hop-kim-nhom-kinh-cuong-luc.jpg")
    mot_sp(HA, "Hasoco BAT95R1-50", 4.6, "den-chong-chay-no-hasoco-bat95r1-50-than-tron-kinh-bao-ve.jpg")
    mot_sp(ZA, "Zalaa bulb E27 trong chụp chống nổ", 4.4, "bong-bulb-led-e27-zalaa-trong-chup-thep-kinh-chong-no.jpg")
    mot_sp(LI, "Lizuvi BAT95T", 4.4, "den-pha-chong-chay-no-bat95t-than-hop-kim-nhom-mat-kinh.jpg")
    mot_sp(DM, "Duhal DCN0502", 4.6, "den-cong-nghiep-chong-no-duhal-dcn0502-than-hop-kim-nhom.jpg")
    mot_sp(HL, "HALEDCO HLEP4-50W", 4.6, "den-highbay-tron-chong-chay-no-haledco-hlep4-50w-than-duc.jpg")
    dau_cap("dau-cap-chong-no-lap-kin-dung-cach-tren-den-50w.jpg")
    # Bang va so do
    m.luu(m.bang_so_sanh(
        ["Model", "Dạng đèn", "Quang thông", "Cấp IP", "Ký hiệu Ex trên trang"],
        [["Hodiled HO-CNEXP-50", "Máng, chụp nhựa PC", "5.000 lm", "IP65", "Trang không nêu"],
         ["Duhal DCN2050", "Đèn pha", "5.500 lm", "IP65", "Trang không nêu"],
         ["Hasoco BAT95R1-50", "Trang không nêu rõ", "6.500 lm", "IP66", "Ex d emb IIC T6 Gb"],
         ["Zalaa ZXCC-Buld-E27", "Bulb E27 trong chụp", "Số chung cả dòng", "IP54-IP65 (cả dòng)", "Exd IIC T6 Gb (cả dòng)"],
         ["Lizuvi BAT95T", "Đèn pha", "6.500-32.500 lm (cả dải)", "IP66", "Ex demb IIC T6 Gb"],
         ["Duhal DCN0502", "Đèn công nghiệp", "5.000 lm", "IP65", "Trang không nêu"],
         ["HALEDCO HLEP4-50W", "Highbay tròn", "6.500 lm", "IP66", "Ex d IIB T6 Gb"]],
        "So sánh 7 đèn LED chống cháy nổ 50W theo trang nguồn",
        "Dòng Zalaa và BAT95T là số chung cả dòng, không phải riêng bản 50W",
        ghi_chu="Số liệu theo trang nguồn mở ngày 02/12/2026", cot_dau_rong=0.24),
        TM, "bang-so-sanh-bay-den-chong-no-50w-theo-quang-thong-ip-ex.jpg")
    m.luu(m.bang_so_sanh(
        ["Công suất", "40W", "50W", "100W"],
        [["Quang thông một đèn", "5.200 lm (ước tính)", "6.500 lm (công bố)", "13.000 lm (ước tính)"],
         ["Số đèn cho kho 8 x 12 m", "6 đèn", "5 đèn", "3 đèn"],
         ["Tổng công suất", "240W", "250W", "300W"]],
        "Số đèn 40W, 50W, 100W cho kho 8 x 12 m ở 200 lux",
        "Giả định UF = 0,8, MF = 0,8, độ rọi trung bình 200 lux",
        ghi_chu="Ước tính, cần tính bằng DIALux theo mặt bằng thực tế"),
        TM, "bang-so-sanh-so-den-chong-no-40w-50w-100w-kho-8x12m.jpg")
    nhan_ex("nhan-den-chong-no-ky-hieu-ex-ip-chu-thich-tung-phan-50w.jpg")
    m.luu(m.luoi_bo_tri(12, 8, 3, 2, "Bố trí 6 đèn 50W xếp 2 hàng x 3 đèn trong kho 8 x 12 m",
                        "Các đèn cách nhau khoảng 4 m"),
          TM, "so-do-bo-tri-6-den-chong-no-50w-kho-8x12m.jpg")

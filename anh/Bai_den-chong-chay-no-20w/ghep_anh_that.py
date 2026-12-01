"""Ghep anh san pham that (trang hang) cho Bai_den-chong-chay-no-20w.md: khong ve, khong AI.
Chay: python anh/Bai_den-chong-chay-no-20w/ghep_anh_that.py  (can anh trong _goc/, xem --ghi-chu trong anh.json)
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import mau_anh as m  # noqa: E402
from matplotlib.patches import Circle, FancyBboxPatch  # noqa: E402

TM = os.path.dirname(os.path.abspath(__file__))
G = os.path.join(TM, "_goc")
RD, HL, HS, PG, ZA = (os.path.join(G, f) for f in ("rd.jpg", "hl3.jpg", "hs1.jpg", "pg_c.jpg", "za1.jpg"))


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
    from PIL import Image
    fig = m.hinh(4.1)
    ax, h = m._truc_nen(fig)
    im = Image.open(HL).convert("RGB")
    zoom = im.crop((50, 215, 250, 335))
    rong_l = 3.3
    m._dat_anh(fig, m._cat_vien_trang(m._lam_trang_nen(im), 0.03), 0.3, 0.6, rong_l, h - 0.9, vua=True)
    x2 = 0.3 + rong_l + 0.3
    rong_r = m.RONG_IN - 0.3 - x2
    ax.add_patch(FancyBboxPatch((x2, 0.6), rong_r, h - 0.9, boxstyle="round,pad=0,rounding_size=0.06",
                                fc="white", ec=m.NAVY, lw=1.4))
    m._dat_anh(fig, zoom, x2 + 0.08, 0.68, rong_r - 0.16, h - 1.06, vua=True)
    m._chu_vua(ax, 0.3 + rong_l / 2, 0.3, "HALEDCO HLEP1-20w, nhìn toàn thân", rong_l, 10.5, weight="bold", color=m.NAVY)
    m._chu_vua(ax, x2 + rong_r / 2, 0.3, "Phóng to: đầu cáp và dây dẫn vào thân đèn", rong_r, 10.5, weight="bold", color=m.NAVY)
    m.luu(fig, TM, ten)


if __name__ == "__main__":
    from PIL import Image
    Image.open(os.path.join(G, "pg1.jpg")).convert("RGB").crop((170, 190, 630, 650)).save(PG, quality=95)
    ten = {
        "tong": "anh-ghep-cac-mau-den-chong-chay-no-20w-thang-tron-bulb.jpg",
        "ba": "ba-dang-den-chong-no-20w-thang-tron-bulb-trong-chup.jpg",
    }
    ds = [RD, HL, HS, PG, ZA]
    nh = ["Rạng Đông CN01 1200/20W.PLUS", "HALEDCO HLEP1-20w", "Hasoco BAT95G-20", "Paragon BCD 200", "Zalaa bulb E27"]
    m.luu(m.luoi_san_pham(ds, nh, khung=True), TM, ten["tong"])
    m.luu(m.luoi_san_pham([RD, HL, ZA], ["Đèn thẳng: Rạng Đông CN01", "Đèn tròn: HALEDCO HLEP1-20w", "Bulb trong chụp: Zalaa E27"], khung=True), TM, ten["ba"])
    mot_sp(RD, "Rạng Đông CN01 1200/20W.PLUS", 4.2, "bo-den-chong-no-thang-1m2-20w-lap-doc-hanh-lang-ky-thuat.jpg", (30, 215, 690, 615))
    mot_sp(HL, "HALEDCO HLEP1-20w", 4.6, "den-tron-chong-no-20w-treo-tran-chieu-diem-tram-bom.jpg")
    mot_sp(HS, "Hasoco BAT95G-20", 4.6, "khu-bon-chua-dau-nho-den-chong-no-20w-gan-tuong.jpg")
    mot_sp(PG, "Paragon BCD 200", 4.6, "den-phong-no-bong-bulb-20w-chup-vong-dem-moi-noi.jpg")
    mot_sp(ZA, "Zalaa bulb E27 trong chụp chống nổ", 4.4, "bong-bulb-e27-20w-dat-trong-chup-thep-kinh-chong-no.jpg")
    dau_cap("dau-cap-chong-no-lap-kin-dung-cach-tren-den-20w.jpg")



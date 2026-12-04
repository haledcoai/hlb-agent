"""Ve so do va ghep anh that cho Bai_den-chong-chay-no-0-6m.md. Chay: python anh/Bai_den-chong-chay-no-0-6m/ve_so_do.py"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import mau_anh as m  # noqa: E402
from matplotlib.patches import FancyBboxPatch, Rectangle  # noqa: E402
from PIL import Image  # noqa: E402

TM = os.path.dirname(os.path.abspath(__file__))
G = os.path.join(TM, "_goc")


def bang():
    cot = ["Mẫu", "Mức xác minh", "Công suất", "Quang thông", "Cấp IP"]
    dong = [
        ["Mẫu 1", "Đầy đủ", "9W", "1.170 lm", "IP66"],
        ["Mẫu 2", "Một phần", "-", "-", "IP65"],
        ["Mẫu 3", "Một phần", "-", "130 x công suất", "IP66"],
        ["Mẫu 4", "Chưa xác minh", "20W", "1.850 lm", "-"],
        ["Mẫu 5", "Chưa xác minh", "10W-20W", "-", "IP54"],
        ["Mẫu 6", "Chưa xác minh", "-", "-", "IP54 và IP66"],
        ["Mẫu 7", "Chưa xác minh", "9W", "trên 130 lm/W", "IP65"],
        ["Mẫu 8", "Chưa xác minh", "9W", "-", "IP65"],
        ["Mẫu 9", "Chưa xác minh", "9W", "-", "-"],
        ["Mẫu 10", "Chưa xác minh", "-", "-", "IP54"],
    ]
    dong = [[x if x != "-" else "-" for x in r] for r in dong]
    return m.bang_so_sanh(cot, dong, "So sánh 10 đèn chống cháy nổ 0.6m theo mức xác minh", cot_dau_rong=0.14)


def nhan():
    fig = m.hinh(4.2)
    ax, h = m._truc_nen(fig)
    ax.add_patch(FancyBboxPatch((1.3, h - 1.95), 5.6, 0.95, boxstyle="round,pad=0,rounding_size=0.08", fc=m.LIGHT, ec=m.NAVY, lw=2))
    ax.text(3.0, h - 1.47, "Ex d IIB T6", ha="center", va="center", fontsize=24, weight="bold", color=m.NAVY)
    ax.text(5.9, h - 1.47, "IP66", ha="center", va="center", fontsize=24, weight="bold", color=m.AMBER_DAM)
    muc = [(0.95, "Ex", "Dùng được trong\nkhí quyển nổ"), (2.35, "d", "Vỏ chịu nổ"),
           (3.65, "IIB", "Nhóm khí"), (5.1, "T6", "Bề mặt tối đa 85°C"), (7.0, "IP66", "Kín bụi, chịu tia\nnước mạnh")]
    for x, k, mo in muc:
        ax.text(x, h - 2.5, k, ha="center", va="center", fontsize=15, weight="bold", color=m.NAVY)
        ax.text(x, h - 3.1, mo, ha="center", va="center", fontsize=12, color=m.CHU, linespacing=1.3)
    m.tieu_de(fig, "Cách đọc nhãn Ex và IP của đèn chống nổ")
    m.luu(fig, TM, "nhan-den-chong-no-ky-hieu-ex-ip-chu-thich-0-6m.jpg")


def bo_tri():
    fig = m.hinh(5.2)
    ax, h = m._truc_nen(fig)
    x0, y0, dai, rong = 1.0, 0.95, 6.0, 3.0  # 4 m x 3 m, 1,5 inch moi m
    ax.add_patch(Rectangle((x0, y0), dai, rong * 1.0, fc=m.LIGHT, ec=m.NAVY, lw=2))
    kc = dai / 3
    for i in range(3):
        cx = x0 + kc / 2 + i * kc
        ax.add_patch(Rectangle((cx - 0.45, y0 + rong / 2 - 0.09), 0.9, 0.18, fc=m.AMBER, ec=m.NAVY, lw=1.2))
    m._mui_ten(ax, (x0, y0 - 0.25), (x0 + dai, y0 - 0.25))
    ax.text(x0 + dai / 2, y0 - 0.5, "4 m", ha="center", va="center", fontsize=12, weight="bold", color=m.GRAY)
    m._mui_ten(ax, (x0 - 0.25, y0), (x0 - 0.25, y0 + rong))
    ax.text(x0 - 0.5, y0 + rong / 2, "3 m", ha="center", va="center", rotation=90, fontsize=12, weight="bold", color=m.GRAY)
    xa = x0 + kc / 2
    m._mui_ten(ax, (xa, y0 + rong / 2 + 0.55), (xa + kc, y0 + rong / 2 + 0.55), m.NAVY)
    ax.text(xa + kc / 2, y0 + rong / 2 + 0.8, "khoảng 1,3 m", ha="center", va="center", fontsize=11.5, weight="bold", color=m.NAVY)
    ax.text(x0 + dai + 0.15, y0 + rong / 2, "3 bộ\n0,6 m", ha="left", va="center", fontsize=11.5, weight="bold", color=m.AMBER_DAM, linespacing=1.3)
    m.tieu_de(fig, "Bố trí 3 bộ đèn 0,6 m trong phòng 3 x 4 m")
    m.luu(fig, TM, "so-do-bo-tri-3-bo-den-chong-no-0-6m-phong-3x4m.jpg")


def chong_am():
    os.makedirs(G, exist_ok=True)
    for ten in ("at_don", "at_doi"):
        im = Image.open(os.path.join(G, ten + ".png")).convert("RGB")
        im.crop((0, 125, im.width, im.height)).save(os.path.join(G, ten + "_cat.png"))
    ds = [os.path.join(G, "at_don_cat.png"), os.path.join(G, "at_doi_cat.png")]
    m.luu(m.luoi_san_pham(ds), TM, "anh-ghep-mang-den-chong-am-dai-0-6m.jpg")


if __name__ == "__main__":
    m.luu(bang(), TM, "bang-so-sanh-muoi-den-chong-no-0-6m-theo-muc-xac-minh-ip.jpg")
    nhan()
    bo_tri()
    chong_am()

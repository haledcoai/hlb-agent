"""Vẽ sơ đồ, biểu đồ cho bài den-led-highbay-chong-chay-no. Số liệu lấy đúng theo bài (đọc 09/12/2026).
Không ghi tên model trong ảnh: thứ tự "Mẫu 1, 2..." theo thứ tự nêu trong đoạn giá, tên ghi ở chú thích.
Chạy: python anh/Bai_den-led-highbay-chong-chay-no/ve_so_do.py"""
import os
import sys

OUT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(OUT)), "tools"))
from mau_anh import (AMBER, AMBER_DAM, CHU, GRAY, LIGHT, NAVY, RONG_IN, Rectangle, FancyBboxPatch,  # noqa: E402
                     hinh, luoi_bo_tri, luu, plt, so_vn, tieu_de)


def tr(x):
    return so_vn(x, 2)


def khoang_gia(ten_file, tieu, gia):
    """gia: list (min, max) triệu đồng, min == max là giá đơn."""
    n = len(gia)
    fig = hinh(max(4.0, 1.9 + 0.62 * n))
    h = fig.get_figheight()
    ax = fig.add_axes([0.13, 0.7 / h, 0.8, 1 - 1.75 / h])
    top = max(b for _, b in gia)
    ax.set_xlim(0, top * 1.22)
    ax.set_xticks(range(0, int(top * 1.22) + 1, 2))
    ax.set_ylim(-0.6, n - 0.4)
    ax.invert_yaxis()
    for i, (a, b) in enumerate(gia):
        mau = NAVY if a != b else AMBER
        if a != b:
            ax.barh(i, b - a, left=a, height=0.42, color=mau)
            ax.text(a - top * 0.015, i, tr(a), ha="right", va="center", fontsize=11, weight="bold", color=CHU)
            ax.text(b + top * 0.015, i, tr(b), ha="left", va="center", fontsize=11, weight="bold", color=CHU)
        else:
            ax.plot([a], [i], marker="D", ms=11, color=mau)
            ax.text(a + top * 0.025, i, tr(a), ha="left", va="center", fontsize=11, weight="bold", color=CHU)
    ax.set_yticks(range(n), ["Mẫu %d" % (i + 1) for i in range(n)], fontsize=11, color=CHU)
    ax.set_xlabel("triệu đồng mỗi bộ", fontsize=10.5, color=GRAY)
    ax.tick_params(axis="x", labelsize=10, colors=GRAY)
    ax.xaxis.set_major_formatter(plt.matplotlib.ticker.FuncFormatter(lambda v, _: so_vn(v)))
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.grid(axis="x", color="#e3e8ef", lw=0.8)
    ax.set_axisbelow(True)
    tieu_de(fig, tieu)
    luu(fig, OUT, ten_file)


def quang_thong():
    nhom = [("50W", 5500, 6500), ("100W", 11000, 13000), ("150W", 16500, 19500), ("200W", 22000, 26000)]
    fig = hinh(4.8)
    h = fig.get_figheight()
    ax = fig.add_axes([0.11, 0.8 / h, 0.86, 1 - 1.8 / h])
    for i, (_, a, b) in enumerate(nhom):
        ax.bar(i, b - a, bottom=a, width=0.5, color=NAVY)
        ax.text(i, b + 700, so_vn(b), ha="center", va="bottom", fontsize=11, weight="bold", color=CHU)
        ax.text(i, a - 700, so_vn(a), ha="center", va="top", fontsize=11, weight="bold", color=CHU)
    ax.set_ylim(0, 29500)
    ax.set_xlim(-0.6, 3.6)
    ax.set_xticks(range(4), [n for n, _, _ in nhom], fontsize=12, weight="bold", color=CHU)
    ax.set_ylabel("quang thông (lm)", fontsize=10.5, color=GRAY)
    ax.tick_params(axis="y", labelsize=10, colors=GRAY)
    ax.yaxis.set_major_formatter(plt.matplotlib.ticker.FuncFormatter(lambda v, _: so_vn(v)))
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.grid(axis="y", color="#e3e8ef", lw=0.8)
    ax.set_axisbelow(True)
    tieu_de(fig, "Khoảng quang thông các model theo mức công suất")
    luu(fig, OUT, "bieu-do-quang-thong-model-highbay-chong-no-theo-cong-suat.jpg")


def ky_hieu_ex():
    fig = hinh(5.0)
    h = fig.get_figheight()
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, RONG_IN)
    ax.set_ylim(0, h)
    ax.axis("off")
    tieu_de(fig, "Đọc ký hiệu Ex d IIC T6 Gb và cấp IP66")
    cac = [("Ex", "Có chứng nhận\ndùng trong\nmôi trường khí nổ"),
           ("d", "Kiểu bảo vệ:\nvỏ chịu nổ"),
           ("IIC", "Nhóm khí, IIC\nkhắt khe nhất"),
           ("T6", "Cấp nhiệt độ\nbề mặt đèn"),
           ("Gb", "Dùng được\ntại Zone 1\nvà Zone 2")]
    w, g, x0 = 1.34, 0.1, 0.35
    for i, (k, mt) in enumerate(cac):
        x = x0 + i * (w + g)
        ax.add_patch(FancyBboxPatch((x, 3.0), w, 0.85, boxstyle="round,pad=0,rounding_size=0.08", fc=NAVY, ec="none"))
        ax.text(x + w / 2, 3.42, k, ha="center", va="center", fontsize=22, weight="bold", color="white")
        ax.text(x + w / 2, 2.85, mt, ha="center", va="top", fontsize=11, color=CHU, linespacing=1.3)
    ax.plot([0.35, RONG_IN - 0.35], [1.5, 1.5], color="#c9d1dc", lw=1)
    for x, so, mau, mt in ((0.35, "6", NAVY, "Số thứ nhất: kín bụi"), (3.0, "6", AMBER, "Số thứ hai: chịu tia nước mạnh")):
        ax.add_patch(FancyBboxPatch((x, 0.45), 0.7, 0.7, boxstyle="round,pad=0,rounding_size=0.08", fc=mau, ec="none"))
        ax.text(x + 0.35, 0.8, so, ha="center", va="center", fontsize=22, weight="bold", color="white")
        ax.text(x + 0.85, 0.8, mt, ha="left", va="center", fontsize=11.5, color=CHU, weight="bold")
    ax.text(0.35, 1.3, "Cấp bảo vệ IP66", ha="left", va="bottom", fontsize=12, weight="bold", color=AMBER_DAM)
    luu(fig, OUT, "so-do-doc-ky-hieu-ex-ip-tren-nhan-den-highbay.jpg")


def chieu_cao_cong_suat():
    fig = hinh(5.2)
    h = fig.get_figheight()
    ax = fig.add_axes([0.04, 0.3 / h, 0.92, 1 - 1.2 / h])
    ax.set_xlim(0, 12)
    ax.set_ylim(-0.8, 13.2)
    ax.axis("off")
    ax.add_patch(Rectangle((2.8, 0), 8.2, 12, fc=LIGHT, ec=NAVY, lw=2))
    bands = [(0, 6, "Dưới 6 m", "50W-100W", "#fff6e5"), (6, 10, "6-10 m", "100W-150W", "#ffe9bf"),
             (10, 12, "Trên 10 m", "200W-250W", "#ffd98a")]
    for lo, hi, ten, cs, mau in bands:
        ax.add_patch(Rectangle((2.8, lo), 8.2, hi - lo, fc=mau, ec="none"))
        ax.plot([2.8, 11], [hi, hi], color=GRAY, lw=1, ls="--")
        ax.text(0.1, (lo + hi) / 2, ten, va="center", fontsize=12, weight="bold", color=NAVY)
        ax.text(6.9, (lo + hi) / 2, cs, ha="center", va="center", fontsize=17, weight="bold", color=NAVY)
    ax.plot([2.8, 11], [0, 0], color=NAVY, lw=3)
    ax.text(2.55, 0, "0 m", ha="right", va="center", fontsize=11, color=GRAY)
    for v in (6, 10, 12):
        ax.text(2.55, v, "%d m" % v, ha="right", va="center", fontsize=11, color=GRAY)
    tieu_de(fig, "Mức công suất gợi ý theo chiều cao lắp")
    luu(fig, OUT, "so-do-chieu-cao-lap-va-cong-suat-den-highbay-chong-no.jpg")


if __name__ == "__main__":
    ky_hieu_ex()
    quang_thong()
    khoang_gia("bieu-do-khoang-gia-den-highbay-chong-no-50w.jpg", "Khoảng giá đèn highbay chống nổ 50W",
               [(1.459425, 2.6535), (1.416649, 2.575725), (1.28, 1.28)])
    khoang_gia("bieu-do-khoang-gia-den-highbay-chong-no-100w.jpg", "Khoảng giá đèn highbay chống nổ 100W",
               [(2.626965, 4.7763), (2.319983, 4.21815), (1.15, 1.15), (2.0, 2.0)])
    khoang_gia("bieu-do-khoang-gia-den-highbay-chong-no-150w.jpg", "Khoảng giá đèn highbay chống nổ 150W",
               [(4.076325, 7.4115), (4.403438, 8.00625), (2.65, 2.65), (1.55, 1.55), (3.04, 3.04)])
    khoang_gia("bieu-do-khoang-gia-den-highbay-chong-no-200w.jpg", "Khoảng giá đèn highbay chống nổ 200W",
               [(4.8312, 8.784), (4.52925, 8.235), (2.05, 2.05), (3.6, 3.6)])
    chieu_cao_cong_suat()
    luu(luoi_bo_tri(20, 12, 3, 2, "Bố trí 6 đèn 150W trong kho 12 x 20 m"), OUT,
        "so-do-bo-tri-6-den-highbay-chong-no-kho-12x20m.jpg")

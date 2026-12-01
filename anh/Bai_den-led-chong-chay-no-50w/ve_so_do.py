"""Ve anh minh hoa cho bai Bai_den-led-chong-chay-no-50w.
So lieu lay tu bai: kho 8 x 12 m, tran khoang 5 m, 4 den 50W luoi 2 x 2, quang thong uoc tinh 4.500 lm (50W)
va 9.000 lm (100W). Hinh minh hoa tuong doi, khong phai so do. Chay lai se ghi de anh da duyet.
"""
import os
import sys

sys.path.insert(0, "/home/user/hlb-agent/tools")
import mau_anh as m  # noqa: E402
from matplotlib.patches import Circle, Ellipse, FancyBboxPatch, Polygon, Rectangle  # noqa: E402

OUT = "/home/user/hlb-agent/anh/Bai_den-led-chong-chay-no-50w"
os.makedirs(OUT, exist_ok=True)

NAVY, AMBER, GRAY, LIGHT = m.NAVY, m.AMBER, m.GRAY, m.LIGHT
AMBER_DAM = m.AMBER_DAM
GREEN, RED = "#2e7d32", "#c62828"
MINH_HOA = "Hình minh họa vẽ bằng Python, không phải công trình hay sản phẩm thật"


def anh_highbay():
    h = 4.8
    fig = m.hinh(h)
    ax, _ = m._truc_nen(fig)
    san, tran = 0.7, 3.5
    ax.add_patch(Rectangle((0, 0), m.RONG_IN, san, fc="#dfe4ea", ec="none"))
    ax.plot([0, m.RONG_IN], [san, san], color=NAVY, lw=2)
    ax.plot([0, m.RONG_IN], [tran, tran], color=GRAY, lw=1.2, ls="--")
    ax.text(7.9, tran + 0.1, "trần khoảng 5 m", ha="right", fontsize=11, color=GRAY)
    ax.plot([4.1, 4.1], [tran, 3.22], color=GRAY, lw=1.2)
    ax.add_patch(Rectangle((3.4, 3.0), 1.4, 0.22, fc=NAVY, ec="none"))
    ax.add_patch(Ellipse((4.1, 2.95), 1.4, 0.3, fc=AMBER, alpha=0.9, ec="none"))
    ax.add_patch(Polygon([(3.3, 2.95), (4.9, 2.95), (6.3, san), (1.9, san)], closed=True, fc=AMBER, alpha=0.25, ec="none"))
    for x, w, hh in [(0.4, 0.9, 1.6), (1.6, 0.6, 0.8), (6.9, 0.9, 1.5)]:
        ax.add_patch(Rectangle((x, san), w, hh, fc="#aab4c2", ec=GRAY, lw=1))
    ax.text(4.1, 1.3, "vùng sáng dưới đèn", ha="center", fontsize=11.5, weight="bold", color=AMBER_DAM)
    m.tieu_de(fig, "Đèn highbay tròn treo trần trong kho nhỏ",
              "Đèn chiếu thẳng xuống, phủ đều một vùng quanh đèn")
    m.chan_trang(fig, MINH_HOA)
    return fig


def anh_pha_cot():
    h = 4.8
    fig = m.hinh(h)
    ax, _ = m._truc_nen(fig)
    san = 0.7
    ax.add_patch(Rectangle((0, 0), m.RONG_IN, san, fc="#dfe4ea", ec="none"))
    ax.plot([0, m.RONG_IN], [san, san], color=NAVY, lw=2)
    for x in (0.5, 3.1):
        ax.add_patch(FancyBboxPatch((x, san), 2.3, 1.5, boxstyle="round,pad=0,rounding_size=0.5",
                                    fc="#c9d3df", ec=NAVY, lw=1.5))
    ax.text(1.65, 2.4, "bồn chứa", ha="center", fontsize=11.5, weight="bold", color=NAVY)
    ax.text(4.25, 2.4, "bồn chứa", ha="center", fontsize=11.5, weight="bold", color=NAVY)
    ax.add_patch(Rectangle((6.9, san), 0.14, 2.9, fc=GRAY, ec="none"))
    ax.add_patch(Rectangle((6.2, 3.5), 1.0, 0.3, fc=NAVY, ec="none"))
    ax.add_patch(Polygon([(6.25, 3.5), (6.6, 3.5), (5.6, san), (1.2, san)], closed=True, fc=AMBER, alpha=0.25, ec="none"))
    ax.text(7.15, 1.2, "vùng chiếu", ha="left", fontsize=11, weight="bold", color=AMBER_DAM)
    m.tieu_de(fig, "Đèn pha chống cháy nổ gắn cột chiếu khu bồn chứa",
              "Hạ góc chiếu, lệch khỏi lối đi, bồn lớn cần nhiều đèn")
    m.chan_trang(fig, MINH_HOA)
    return fig


def anh_e27():
    h = 4.6
    fig = m.hinh(h)
    ax, _ = m._truc_nen(fig)
    san, tran = 0.7, 3.5
    ax.add_patch(Rectangle((0, san), m.RONG_IN, tran - san, fc="#f3f5f8", ec="none"))
    ax.plot([0, m.RONG_IN], [san, san], color=NAVY, lw=2)
    ax.plot([0, m.RONG_IN], [tran, tran], color=GRAY, lw=1.2, ls="--")
    ax.plot([4.1, 4.1], [tran, 2.98], color=GRAY, lw=1.2)
    ax.add_patch(Rectangle((3.85, 2.8), 0.5, 0.18, fc=GRAY, ec="none"))
    ax.add_patch(Ellipse((4.1, 2.45), 0.8, 0.7, fc=AMBER, alpha=0.9, ec=AMBER_DAM, lw=1))
    ax.add_patch(Ellipse((4.1, 0.72), 3.4, 0.35, fc=AMBER, alpha=0.3, ec="none"))
    ax.text(4.8, 2.85, "đui E27", ha="left", fontsize=11.5, weight="bold", color=NAVY)
    ax.text(7.9, 1.25, "vệt sáng trên sàn", ha="right", fontsize=11, color=AMBER_DAM, weight="bold")
    m.tieu_de(fig, "Đèn tròn đui E27 chống cháy nổ ở hành lang kho",
              "Hợp hành lang hẹp, trần thấp, nơi highbay quá lớn")
    m.chan_trang(fig, MINH_HOA)
    return fig


def anh_chieu_cao():
    h = 5.0
    fig = m.hinh(h)
    ax, _ = m._truc_nen(fig)
    san, scale = 0.6, 0.6
    tran = san + 5 * scale
    ax.add_patch(Rectangle((0, 0), m.RONG_IN, san, fc="#dfe4ea", ec="none"))
    ax.plot([0, m.RONG_IN], [san, san], color=NAVY, lw=2)
    ax.plot([0, m.RONG_IN], [tran, tran], color=GRAY, lw=1.2, ls="--")
    ax.text(7.9, tran - 0.25, "trần", ha="right", fontsize=11, color=GRAY)
    ax.add_patch(Rectangle((3.6, tran - 0.14), 1.0, 0.14, fc=NAVY, ec="none"))
    ax.add_patch(Polygon([(3.7, tran - 0.14), (4.5, tran - 0.14), (5.9, san), (2.3, san)], closed=True,
                         fc=AMBER, alpha=0.25, ec="none"))
    m._mui_ten(ax, (0.7, san), (0.7, tran), GRAY)
    ax.text(0.42, (san + tran) / 2, "5 m", rotation=90, va="center", ha="center", fontsize=12, weight="bold", color=GRAY)
    ax.text(4.1, 1.2, "vùng sáng trên sàn", ha="center", fontsize=11.5, weight="bold", color=AMBER_DAM)
    m.tieu_de(fig, "Đèn 50W treo trần 5 m và vùng sáng trên sàn kho",
              "Treo quá cao thì độ rọi sàn tụt, treo quá thấp thì chói và vùng sáng hẹp")
    m.chan_trang(fig, m.DIALUX)
    return fig


def anh_vung_sang():
    h = 5.0
    fig = m.hinh(h)
    ax, _ = m._truc_nen(fig)
    cy, r0 = 2.4, 0.85
    cases = [
        (1.7, "40W", 0.8, "vùng sáng nhỏ nhất"),
        (4.1, "50W", 1.0, "ước tính 4.500 lm"),
        (6.5, "100W", 1.41, "ước tính 9.000 lm"),
    ]
    for cx, ten, ty, sub in cases:
        r = r0 * ty
        ax.add_patch(Circle((cx, cy), r, fc=AMBER, alpha=0.3, ec=AMBER_DAM, lw=1.5))
        ax.add_patch(Circle((cx, cy), 0.08, fc=NAVY, ec="none"))
        ax.text(cx, 0.85, ten, ha="center", fontsize=13, weight="bold", color=NAVY)
        ax.text(cx, 0.55, sub, ha="center", fontsize=10.5, color=GRAY)
    m.tieu_de(fig, "Vùng sáng của đèn 40W, 50W và 100W cùng độ cao lắp",
              "Công suất càng lớn vùng sáng càng rộng (minh họa tương đối)")
    m.chan_trang(fig, "Bán kính minh họa tương đối, không phải số đo. Số thật cần tính bằng DIALux")
    return fig


def anh_luoi():
    return m.luoi_bo_tri(12, 8, 2, 2, "Bố trí 4 đèn 50W lưới 2 x 2 trong kho 8 x 12 m",
                         "Mỗi đèn phụ trách ô khoảng 4 x 6 m")


def anh_nhan():
    h = 5.0
    fig = m.hinh(h)
    ax, _ = m._truc_nen(fig)
    ten = ["Ex", "db", "IIC", "T6", "Gb"]
    rong = [0.9, 0.9, 1.3, 1.1, 1.1]
    gap = 0.12
    tong = sum(rong) + gap * (len(ten) - 1)
    x = (m.RONG_IN - tong) / 2
    for t, w in zip(ten, rong):
        ax.add_patch(Rectangle((x, 3.25), w, 0.7, fc="white", ec=NAVY, lw=1.5))
        ax.text(x + w / 2, 3.6, t, ha="center", va="center", fontsize=15, weight="bold", color=NAVY)
        ax.add_patch(Circle((x + w / 2, 2.85), 0.17, fc=AMBER, ec="none"))
        ax.text(x + w / 2, 2.85, str(ten.index(t) + 1), ha="center", va="center", fontsize=11, weight="bold", color=NAVY)
        x += w + gap
    dong = [
        "1. Ex: thiết bị dùng được trong khí quyển nổ",
        "2. db: kiểu bảo vệ, vỏ chịu nổ",
        "3. IIC: nhóm khí, IIC gồm cả hydro và acetylene",
        "4. T6: bề mặt đèn không vượt khoảng 85°C",
        "5. Gb: mức bảo vệ thiết bị cho vùng khí 1",
    ]
    for i, d in enumerate(dong):
        ax.text(1.0, 2.35 - i * 0.36, d, ha="left", va="center", fontsize=12, color=m.CHU)
    m.tieu_de(fig, "Ký hiệu Ex db IIC T6 Gb trên nhãn đèn chống cháy nổ",
              "Mỗi phần cho biết một điều kiện cần đối chiếu")
    m.chan_trang(fig, "Nhãn minh họa, không phải nhãn của model cụ thể")
    return fig


def anh_cau_tao():
    h = 5.0
    fig = m.hinh(h)
    ax, _ = m._truc_nen(fig)
    ax.add_patch(Rectangle((2.6, 1.5), 3.0, 1.3, fc="#d9dee6", ec=NAVY, lw=2))
    ax.add_patch(Rectangle((2.9, 1.8), 2.4, 0.3, fc=AMBER, alpha=0.5, ec="none"))
    ax.add_patch(Rectangle((2.6, 2.8), 3.0, 0.07, fc="#333333", ec="none"))
    ax.add_patch(Rectangle((2.3, 2.87), 3.6, 0.33, fc="#cfe8f5", ec=GRAY, lw=1))
    marks = [(1, (1.2, 2.2), (2.6, 2.1)), (2, (1.2, 3.25), (2.4, 3.05)), (3, (7.0, 2.8), (5.6, 2.83))]
    for n, (mx, my), (tx, ty) in marks:
        ax.plot([mx, tx], [my, ty], color=GRAY, lw=1)
        ax.add_patch(Circle((mx, my), 0.18, fc=AMBER, ec=NAVY, lw=1))
        ax.text(mx, my, str(n), ha="center", va="center", fontsize=11, weight="bold", color=NAVY)
    dong = [
        "1. Vỏ hợp kim nhôm, thép hoặc inox, tùy model",
        "2. Kính cường lực, không dùng kính thường",
        "3. Gioăng kín giữa kính và thân đèn, không chai nứt",
    ]
    for i, d in enumerate(dong):
        ax.text(1.0, 1.15 - i * 0.3, d, ha="left", va="center", fontsize=11.5, color=m.CHU)
    m.tieu_de(fig, "Cấu tạo vỏ, kính và gioăng của đèn chống cháy nổ",
              "Minh họa cấu tạo, không đúng tỷ lệ của model cụ thể")
    m.chan_trang(fig, MINH_HOA)
    return fig


def anh_goc_chieu():
    h = 5.0
    fig = m.hinh(h)
    ax, _ = m._truc_nen(fig)
    san = 0.9
    cases = [
        (1.7, 2.9, 0.45, "treo cao: góc hẹp"),
        (4.1, 2.1, 0.9, "treo giữa: góc vừa"),
        (6.5, 1.3, 1.3, "treo thấp: góc rộng"),
    ]
    ax.add_patch(Rectangle((0, 0), m.RONG_IN, san, fc="#dfe4ea", ec="none"))
    for cx, hh, hw, ten in cases:
        ax.add_patch(Polygon([(cx - 0.05, san + hh), (cx + 0.05, san + hh), (cx + hw, san), (cx - hw, san)],
                             closed=True, fc=AMBER, alpha=0.3, ec="none"))
        ax.add_patch(Rectangle((cx - 0.35, san + hh - 0.12), 0.7, 0.12, fc=NAVY, ec="none"))
        ax.text(cx, 0.55, ten, ha="center", fontsize=11.5, weight="bold", color=NAVY)
    m.tieu_de(fig, "Ba góc chiếu của đèn 50W ở các độ cao treo khác nhau",
              "Treo cao dùng góc hẹp để ánh sáng xuống tới sàn, treo thấp dùng góc rộng")
    m.chan_trang(fig, MINH_HOA)
    return fig


def anh_giay_to():
    h = 4.6
    fig = m.hinh(h)
    ax, _ = m._truc_nen(fig)
    cards = [
        ("Chứng nhận chống nổ", "Đúng model, ghi khớp ký hiệu Ex trên nhãn"),
        ("CO và CQ", "Chứng nhận xuất xứ và chất lượng của lô hàng"),
        ("Kết quả kiểm định", "Khi dự án hoặc cơ quan an toàn yêu cầu"),
        ("Phiếu bảo hành", "Của hãng, khớp mã model và số seri"),
    ]
    for i, (ten, mota) in enumerate(cards):
        x0 = 0.2 + i * 2.0
        ax.add_patch(Rectangle((x0, 1.55), 1.85, 2.0, fc="white", ec=NAVY, lw=1.2))
        ax.add_patch(Rectangle((x0, 3.0), 1.85, 0.55, fc=NAVY, ec="none"))
        ax.text(x0 + 0.925, 3.27, "Giấy %d" % (i + 1), ha="center", va="center", fontsize=12, weight="bold", color="white")
        ax.text(x0 + 0.925, 2.9, m.xuong_dong(ten, 1.45, 12), ha="center", va="top", fontsize=12, weight="bold", color=NAVY)
        ax.text(x0 + 0.925, 2.2, m.xuong_dong(mota, 1.6, 10.5), ha="center", va="top", fontsize=10.5, color=GRAY)
    ax.text(m.RONG_IN / 2, 1.05, "Giấy tờ phải khớp mã model và số seri của đèn nhận về",
            ha="center", fontsize=12, weight="bold", color=NAVY)
    m.tieu_de(fig, "Bộ giấy tờ cần có khi nhận lô đèn chống cháy nổ",
              "Chứng nhận chống nổ, CO, CQ, kiểm định và bảo hành")
    m.chan_trang(fig, "Minh họa danh mục giấy tờ, không phải giấy của model cụ thể")
    return fig


def anh_day_cap():
    h = 5.0
    fig = m.hinh(h)
    ax, _ = m._truc_nen(fig)
    panels = [
        (0.3, GREEN, "ĐÚNG", "Đầu cáp đúng loại, siết đủ ren, gioăng còn nguyên, kín hoàn toàn."),
        (4.1, RED, "SAI", "Đầu cáp không đạt chuẩn, lỏng ren, thiếu gioăng nên hở vào trong vỏ."),
    ]
    for x0, mau, nhan, note in panels:
        ax.add_patch(Rectangle((x0, 1.6), 3.8, 2.0, fc="white", ec=mau, lw=2.5))
        ax.text(x0 + 1.9, 3.8, nhan, ha="center", va="center", fontsize=14, weight="bold", color=mau)
        ax.add_patch(Rectangle((x0 + 0.5, 2.1), 1.9, 1.2, fc=LIGHT, ec=NAVY, lw=1.5))
        ax.add_patch(Rectangle((x0 + 2.4, 2.4), 0.35, 0.6, fc=GRAY, ec="none"))
        if nhan == "ĐÚNG":
            ax.add_patch(Rectangle((x0 + 2.4, 2.35), 0.35, 0.1, fc="#333333", ec="none"))
            ax.add_patch(Rectangle((x0 + 2.75, 2.25), 0.45, 0.9, fc=NAVY, ec="none"))
        else:
            ax.add_patch(Rectangle((x0 + 2.75, 2.25), 0.45, 0.9, fc=NAVY, ec="none"))
            ax.add_patch(Rectangle((x0 + 2.75 - 0.25, 2.4), 0.2, 0.6, fc="none", ec=RED, lw=1.5, ls="--"))
        ax.add_patch(Rectangle((x0 + 3.2, 2.6), 0.5, 0.3, fc="#333333", ec="none"))
        ax.text(x0 + 0.2, 1.2, m.xuong_dong(note, 3.5, 11), ha="left", va="top", fontsize=11, color=m.CHU)
    m.tieu_de(fig, "Đầu cáp chống nổ lắp đúng và lắp sai trên đèn 50W",
              "Đầu vào dây phải kín, không để hở gioăng")
    m.chan_trang(fig, "Minh họa vẽ bằng Python, không phải đầu cáp của model cụ thể")
    return fig


CAC = [
    ("den-highbay-tron-chong-chay-no-50w-treo-tran-kho.jpg", anh_highbay),
    ("den-pha-chong-chay-no-50w-gan-cot-khu-bon-chua.jpg", anh_pha_cot),
    ("den-tron-e27-chong-chay-no-lap-hanh-lang-kho.jpg", anh_e27),
    ("so-do-chieu-cao-lap-den-chong-no-50w-kho-tran-5m.jpg", anh_chieu_cao),
    ("so-sanh-vung-sang-den-chong-no-40w-50w-100w.jpg", anh_vung_sang),
    ("so-do-bo-tri-4-den-chong-no-50w-kho-8x12m.jpg", anh_luoi),
    ("nhan-den-chong-no-ky-hieu-ex-db-iic-t6-gb-chu-thich.jpg", anh_nhan),
    ("cau-tao-vo-kinh-gioang-den-chong-no-50w.jpg", anh_cau_tao),
    ("goc-chieu-den-chong-no-50w-theo-do-cao-treo.jpg", anh_goc_chieu),
    ("bo-giay-to-chung-nhan-chong-no-co-cq-lo-den.jpg", anh_giay_to),
    ("dau-cap-chong-no-lap-dung-lap-sai-den-50w.jpg", anh_day_cap),
]

if __name__ == "__main__":
    chon = sys.argv[1:]
    for ten, ham in CAC:
        if chon and ten not in chon:
            continue
        m.luu(ham(), OUT, ten)
        print("OK", ten)

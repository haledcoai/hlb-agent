"""Ve 12 anh cho Bai_den-chong-chay-no-20w.md bang Python (khong dung anh model cua hang khac, khong AI).
Moi con so lay tu bai. Chay: python anh/Bai_den-chong-chay-no-20w/ve_so_do.py
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import mau_anh as m  # noqa: E402
from matplotlib.patches import Ellipse, FancyBboxPatch, Polygon, Rectangle, Circle  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402

THU_MUC = os.path.dirname(os.path.abspath(__file__))
NAVY, AMBER, GRAY, LIGHT = m.NAVY, m.AMBER, m.GRAY, m.LIGHT
CHU_MINH_HOA = "Minh họa vẽ bằng Python, không phải ảnh sản phẩm thật."


def khung(cao):
    fig = m.hinh(cao)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, m.RONG_IN)
    ax.set_ylim(0, cao)
    ax.axis("off")
    return fig, ax


def mui_ten(ax, a, b, mau=GRAY):
    ax.annotate("", xy=b, xytext=a, arrowprops=dict(arrowstyle="->", color=mau, lw=1.2))


def chu(ax, x, y, s, co=11, mau=m.CHU, dam=False, ha="left", va="center"):
    ax.text(x, y, s, fontsize=co, color=mau, weight="bold" if dam else "normal", ha=ha, va=va, linespacing=1.3)


def tran_treo(ax, x0, x1, y):
    ax.plot([x0, x1], [y, y], color=GRAY, lw=3)
    for x in range(int(x0 * 10), int(x1 * 10) + 1, 4):
        ax.plot([x / 10, x / 10 + 0.1], [y, y - 0.12], color=GRAY, lw=1)


def nen_san(ax, y, x0=0.3, x1=m.RONG_IN - 0.3):
    ax.plot([x0, x1], [y, y], color="#c9d1dc", lw=2)


# ---------- 1. Bang nguon da doi chieu ----------
def anh_1():
    fig = m.bang_so_sanh(
        cot=["Model", "Nguồn đã mở", "Ghi chú nguồn"],
        dong=[
            ["Rạng Đông CN01 1200/20W.PLUS", "Trang bộ đèn LED chống nổ của Rạng Đông; cửa hàng shoprangdong",
             "Có quang thông và IP54"],
            ["HALEDCO HLEP1-20w", "Trang sản phẩm HLEP1-20w của HALEDCO", "Có mã BAT95G-20, 2.600 lm, IP66"],
            ["Hasoco 20W (BAT95G-20)", "Trang sản phẩm Hasoco, phần ứng dụng", "Có 2.600 lm, IP66, ký hiệu Ex"],
            ["Paragon BCD 200 20W", "Mô tả trên Google", "Chưa mở được trang hãng"],
            ["Zalaa bulb LED E27 20W", "Trang Zalaa", "Số chung cho cả dòng 20W-50W"],
            ["Thiên Lộc máng treo trần 20W", "Mô tả trên Google", "Chỉ có kích thước"],
        ],
        tieu_de_anh="Sáu model đã đối chiếu và nguồn đọc được",
        phu_de="Các trang mở ngày 01/12/2026",
        ghi_chu="Số trong bảng lấy từ trang nguồn, chưa đo lại. Ô không có số nghĩa là trang không công bố.",
    )
    m.luu(fig, THU_MUC, "ket-qua-tim-kiem-google-cum-den-chong-no-20w-ngay-01-12.jpg")


# ---------- 2. Bang so sanh sau model ----------
def anh_2():
    fig = m.bang_so_sanh(
        cot=["Model", "Dạng đèn, kích thước", "Quang thông", "IP", "Ký hiệu Ex"],
        dong=[
            ["Rạng Đông CN01 1200/20W.PLUS", "Thẳng 1,2 m, dài 1320 mm", "2.000 lm (trang hãng)", "IP54", "Trang không nêu"],
            ["HALEDCO HLEP1-20w", "Tròn, D190 x H110 mm", "2.600 lm", "IP66", "Ex de II CT6 Gb"],
            ["Hasoco 20W", "D220 x H270 mm", "2.600 lm", "IP66", "EX demb IIC T6 Gb"],
            ["Paragon BCD 200 20W", "Bulb trong chụp, chưa kiểm tra được", "Chưa kiểm tra được", "Chưa kiểm tra được",
             "Chưa kiểm tra được"],
            ["Zalaa bulb E27 20W", "Bulb E27, trang không nêu kích thước",
             "Không công bố riêng, cả dòng trên 100 lm/W", "IP54-IP65 (cả dòng)", "Exd IIC T6 Gb (cả dòng)"],
            ["Thiên Lộc máng treo trần 20W", "Máng treo trần, φ145 x H350 mm", "Chưa kiểm tra được",
             "Chưa kiểm tra được", "Chưa kiểm tra được"],
        ],
        tieu_de_anh="Sáu đèn chống cháy nổ 20W: thông số công bố",
        phu_de="Theo trang nguồn đọc ngày 01/12/2026",
        ghi_chu="Zalaa là số chung cho cả dòng, không phải số riêng của bản 20W.",
        cot_dau_rong=0.29,
    )
    m.luu(fig, THU_MUC, "bang-so-sanh-sau-den-chong-no-20w-theo-dang-quang-thong-ip.jpg")


# ---------- 3. Den thang 1,2 m doc hanh lang ----------
def anh_3():
    fig, ax = khung(5.0)
    m.tieu_de(fig, "Đèn thẳng 1,2 m lắp treo dọc hành lang", "Thân dài 1.320 mm, treo bằng hai dây")
    tran_treo(ax, 0.5, m.RONG_IN - 0.5, 3.6)
    ax.add_patch(Rectangle((1.0, 2.55), 6.2, 0.5, fc="#dfe6ef", ec=NAVY, lw=1.5))
    ax.add_patch(Rectangle((1.1, 2.55), 6.0, 0.1, fc=AMBER, ec="none"))
    for x in (1.6, 6.6):
        ax.plot([x, x], [3.6, 3.05], color=GRAY, lw=1.2)
    ax.add_patch(Polygon([(1.1, 2.55), (7.1, 2.55), (8.0, 0.95), (0.2, 0.95)], closed=True, fc=AMBER, alpha=0.12, ec="none"))
    nen_san(ax, 0.9)
    mui_ten(ax, (1.0, 3.2), (7.2, 3.2))
    chu(ax, 4.1, 3.4, "1.320 mm (khoảng 1,2 m đèn chiếu sáng)", co=11, ha="center", mau=NAVY, dam=True)
    chu(ax, 0.3, 1.7, "Vùng sáng dọc theo hành lang", co=11, mau=GRAY)
    m.chan_trang(fig, CHU_MINH_HOA)
    m.luu(fig, THU_MUC, "bo-den-chong-no-thang-1m2-20w-lap-doc-hanh-lang-ky-thuat.jpg")


# ---------- 4. Den tron treo tran chieu diem ----------
def anh_4():
    fig, ax = khung(5.0)
    m.tieu_de(fig, "Đèn tròn treo trần chiếu điểm", "Thân cao 110 mm, đường kính 190 mm")
    tran_treo(ax, 0.5, m.RONG_IN - 0.5, 3.6)
    ax.plot([4.1, 4.1], [3.6, 3.35], color=GRAY, lw=1.2)
    ax.add_patch(Polygon([(3.2, 2.9), (5.0, 2.9), (6.6, 0.95), (1.6, 0.95)], closed=True, fc=AMBER, alpha=0.18, ec="none"))
    ax.add_patch(Rectangle((3.15, 2.85), 1.9, 0.5, fc="#dfe6ef", ec=NAVY, lw=1.5))
    ax.add_patch(Ellipse((4.1, 2.85), 1.9, 0.3, fc=AMBER, ec=NAVY, lw=1))
    nen_san(ax, 0.9)
    ax.add_patch(Ellipse((4.1, 0.92), 1.6, 0.18, fc=AMBER, alpha=0.5, ec="none"))
    mui_ten(ax, (5.4, 3.5), (5.4, 2.95))
    chu(ax, 5.6, 3.25, "D190 x H110 mm", co=11, mau=NAVY, dam=True)
    chu(ax, 0.3, 1.7, "Điểm sáng chiếu xuống sàn", co=11, mau=GRAY)
    m.chan_trang(fig, CHU_MINH_HOA)
    m.luu(fig, THU_MUC, "den-tron-chong-no-20w-treo-tran-chieu-diem-tram-bom.jpg")


# ---------- 5. Khu bon chua dau nho, den gan tuong ----------
def anh_5():
    fig, ax = khung(5.2)
    m.tieu_de(fig, "Khu bồn chứa dầu nhỏ: đèn gắn tường")
    ax.add_patch(Rectangle((0.4, 1.0), 0.35, 3.4, fc="#c9d1dc", ec="none"))
    ax.add_patch(Rectangle((0.75, 3.35), 0.7, 0.2, fc=GRAY, ec="none"))
    ax.add_patch(Rectangle((1.0, 3.0), 0.9, 0.42, fc="#dfe6ef", ec=NAVY, lw=1.5))
    ax.add_patch(Polygon([(1.2, 2.95), (1.7, 2.95), (5.2, 0.95), (0.3, 0.95)], closed=True, fc=AMBER, alpha=0.15, ec="none"))
    nen_san(ax, 0.9)
    ax.add_patch(FancyBboxPatch((3.9, 1.2), 3.6, 1.3, boxstyle="round,pad=0.05,rounding_size=0.6", fc=LIGHT, ec=NAVY, lw=1.5))
    chu(ax, 5.7, 1.85, "Bồn chứa dầu", co=12, mau=NAVY, dam=True, ha="center")
    ax.add_patch(Rectangle((3.4, 0.95), 4.6, 2.0, fc="none", ec=GRAY, lw=1.2, ls="--"))
    chu(ax, 3.5, 3.25, "Vùng cần phân loại trước khi chọn đèn", co=11, mau=GRAY)
    chu(ax, 1.2, 4.1, "Đèn gắn tường", co=11, mau=NAVY, dam=True)
    m.chan_trang(fig, "Minh họa vẽ bằng Python. Vùng nguy hiểm do đơn vị thiết kế phân loại, không do HLB.")
    m.luu(fig, THU_MUC, "khu-bon-chua-dau-nho-den-chong-no-20w-gan-tuong.jpg")


# ---------- 6. Bulb trong chup, vong dem moi noi ----------
def anh_6():
    fig, ax = khung(4.8)
    m.tieu_de(fig, "Bóng bulb trong chụp chống nổ: vòng đệm ở mối nối")
    ax.add_patch(FancyBboxPatch((2.6, 1.6), 3.0, 2.5, boxstyle="round,pad=0.02,rounding_size=0.4", fc=LIGHT, ec=GRAY, lw=1.5))
    ax.add_patch(Circle((4.1, 2.9), 0.55, fc="#fff3cc", ec=AMBER, lw=1.5))
    ax.add_patch(Rectangle((3.85, 2.05), 0.5, 0.45, fc=GRAY, ec="none"))
    ax.add_patch(Rectangle((2.5, 1.45), 3.2, 0.2, fc=AMBER, ec=NAVY, lw=1))
    mui_ten(ax, (1.6, 3.6), (3.6, 3.0), NAVY)
    chu(ax, 0.3, 3.9, "Bóng bulb 20W", co=11, mau=NAVY, dam=True)
    mui_ten(ax, (1.6, 1.55), (2.5, 1.55), NAVY)
    chu(ax, 0.3, 1.2, "Vòng đệm ở\nmối nối", co=11, mau=NAVY, dam=True)
    mui_ten(ax, (6.9, 2.6), (5.9, 2.3), GRAY)
    chu(ax, 6.2, 2.0, "Chụp thép\nkính", co=11, mau=GRAY, dam=True)
    m.chan_trang(fig, CHU_MINH_HOA)
    m.luu(fig, THU_MUC, "den-phong-no-bong-bulb-20w-chup-vong-dem-moi-noi.jpg")


# ---------- 7. Bong bulb E27 20W trong chup ----------
def anh_7():
    fig, ax = khung(4.8)
    m.tieu_de(fig, "Bóng bulb E27 20W đặt trong chụp")
    ax.add_patch(FancyBboxPatch((2.7, 1.5), 2.8, 2.6, boxstyle="round,pad=0.02,rounding_size=0.9", fc="#f3f6fa", ec=GRAY, lw=1.5))
    ax.add_patch(Circle((4.1, 2.9), 0.6, fc="#fff3cc", ec=AMBER, lw=1.5))
    ax.add_patch(Rectangle((3.75, 2.0), 0.7, 0.55, fc=GRAY, ec="none"))
    ax.add_patch(Rectangle((3.55, 1.25), 1.1, 0.3, fc=NAVY, ec="none"))
    chu(ax, 0.3, 3.8, "Bóng LED 20W", co=11, mau=NAVY, dam=True)
    mui_ten(ax, (1.7, 3.6), (3.3, 2.95), NAVY)
    chu(ax, 0.3, 1.4, "Đuôi E27", co=11, mau=NAVY, dam=True)
    mui_ten(ax, (1.7, 1.45), (3.55, 1.4), NAVY)
    chu(ax, 6.0, 3.8, "Chụp thép\nkính chống nổ", co=11, mau=GRAY, dam=True)
    mui_ten(ax, (5.9, 3.7), (5.0, 3.2), GRAY)
    m.chan_trang(fig, CHU_MINH_HOA)
    m.luu(fig, THU_MUC, "bong-bulb-e27-20w-dat-trong-chup-thep-kinh-chong-no.jpg")


# ---------- 8. Mang den treo tran thap ----------
def anh_8():
    fig, ax = khung(5.2)
    m.tieu_de(fig, "Máng đèn treo trần 20W: kiểm tra khoảng trống")
    tran_treo(ax, 0.5, m.RONG_IN - 0.5, 4.5)
    k = 0.0075  # 1 mm = 0.0075 inch
    rong, cao = 145 * k, 350 * k
    x0 = 3.0
    ax.plot([x0 + rong / 2 - 0.25, x0 + rong / 2 - 0.25], [4.5, 4.05], color=GRAY, lw=1.2)
    ax.plot([x0 + rong / 2 + 0.25, x0 + rong / 2 + 0.25], [4.5, 4.05], color=GRAY, lw=1.2)
    ax.add_patch(Rectangle((x0, 4.05 - cao), rong, cao, fc="#dfe6ef", ec=NAVY, lw=1.5))
    ax.add_patch(Rectangle((x0, 4.05 - cao), rong, 0.1, fc=AMBER, ec="none"))
    mui_ten(ax, (x0 + rong + 0.3, 4.05), (x0 + rong + 0.3, 4.05 - cao), NAVY)
    chu(ax, x0 + rong + 0.5, 4.05 - cao / 2, "H350 mm", co=11, mau=NAVY, dam=True)
    mui_ten(ax, (x0, 3.7), (x0 + rong, 3.7), NAVY)
    chu(ax, x0 + rong / 2, 3.4, "φ145 mm", co=11, mau=NAVY, dam=True, ha="center")
    chu(ax, 0.3, 1.6, "Khoảng trống dưới trần phải đủ\ncho thân đèn trước khi chọn.", co=11, mau=GRAY)
    nen_san(ax, 0.9)
    m.chan_trang(fig, "Kích thước theo mô tả trên Google. " + CHU_MINH_HOA)
    m.luu(fig, THU_MUC, "mang-den-chong-no-20w-treo-tran-thap-kho-nho.jpg")


# ---------- 9. Ba dang den ----------
def anh_9():
    fig, ax = khung(4.6)
    m.tieu_de(fig, "Ba dạng đèn chống nổ 20W")
    cx = [1.7, 4.1, 6.5]
    # thang
    ax.add_patch(Rectangle((cx[0] - 1.0, 2.9), 2.0, 0.4, fc="#dfe6ef", ec=NAVY, lw=1.5))
    ax.add_patch(Rectangle((cx[0] - 0.9, 2.9), 1.8, 0.08, fc=AMBER, ec="none"))
    # tron
    ax.add_patch(Ellipse((cx[1], 3.1), 1.5, 0.7, fc="#dfe6ef", ec=NAVY, lw=1.5))
    ax.add_patch(Ellipse((cx[1], 3.0), 1.1, 0.25, fc=AMBER, ec="none"))
    # bulb trong chup
    ax.add_patch(FancyBboxPatch((cx[2] - 0.55, 2.7), 1.1, 0.9, boxstyle="round,pad=0.02,rounding_size=0.45", fc=LIGHT, ec=GRAY, lw=1.2))
    ax.add_patch(Circle((cx[2], 3.15), 0.25, fc="#fff3cc", ec=AMBER, lw=1))
    nen_san(ax, 1.9)
    for x, t1, t2 in zip(cx, ["Đèn thẳng", "Đèn tròn", "Bulb trong chụp"],
                         ["Thân dài 1.320 mm", "D190 x H110 mm", "Đuôi E27, 20W"]):
        chu(ax, x, 1.5, t1, co=12, mau=NAVY, dam=True, ha="center")
        chu(ax, x, 1.1, t2, co=11, mau=GRAY, ha="center")
    m.chan_trang(fig, CHU_MINH_HOA)
    m.luu(fig, THU_MUC, "ba-dang-den-chong-no-20w-thang-tron-bulb-trong-chup.jpg")


# ---------- 10. Nhan Ex va IP ----------
def anh_10():
    fig, ax = khung(5.0)
    m.tieu_de(fig, "Đọc nhãn Ex và IP: một nhãn minh họa")
    ax.add_patch(Rectangle((0.8, 3.0), 6.6, 1.1, fc="white", ec=NAVY, lw=2))
    chu(ax, 1.1, 3.55, "Ex d IIB T4 Gb", co=16, mau=NAVY, dam=True)
    chu(ax, 5.6, 3.55, "IP66", co=16, mau=AMBER, dam=True)
    rows = [
        ("Ex", "Đánh dấu thiết bị dùng ở khu có khí, hơi, bụi cháy nổ"),
        ("d", "Loại bảo vệ: vỏ chịu được nổ bên trong (kiểu vỏ chống cháy)"),
        ("IIB", "Nhóm khí của khu, cần khớp với chất có trong khu"),
        ("T4", "Nhiệt độ bề mặt tối đa 135°C, phải thấp hơn nhiệt tự cháy"),
        ("IP66", "Số đầu: chống bụi kín. Số sau: chống tia nước mạnh"),
    ]
    y = 2.6
    for key, mo_ta in rows:
        chu(ax, 0.8, y, key, co=12, mau=NAVY if key != "IP66" else AMBER, dam=True)
        chu(ax, 2.2, y, mo_ta, co=11, mau=m.CHU)
        y -= 0.36
    ax.plot([0.8, 7.4], [y + 0.1, y + 0.1], color="#c9d1dc", lw=1)
    chu(ax, 0.8, y - 0.2, "IP không nói về khả năng chịu nổ bên trong vỏ.", co=11, mau=GRAY)
    m.chan_trang(fig, "Nhãn minh họa, không phải nhãn của model nào. Đọc nhãn thật theo giấy chứng nhận.")
    m.luu(fig, THU_MUC, "nhan-den-chong-no-ky-hieu-ex-ip-chu-thich-tung-phan.jpg")


# ---------- 11. So do bo tri 2 den 4 x 6 m ----------
def anh_11():
    fig = m.luoi_bo_tri(6, 4, 2, 1, "Hai đèn 20W trong phòng 4 x 6 m",
                        phu_de="Mặt bằng, hai đèn đặt đều theo chiều dài 6 m")
    m.luu(fig, THU_MUC, "so-do-bo-tri-2-den-chong-no-20w-phong-4x6m.jpg")


# ---------- 12. Dau cap chong no ----------
def anh_12():
    fig, ax = khung(4.8)
    m.tieu_de(fig, "Đầu cáp chống nổ lắp kín trên đèn 20W")
    ax.add_patch(Rectangle((3.6, 1.4), 4.1, 1.8, fc=LIGHT, ec=NAVY, lw=2))
    ax.add_patch(Rectangle((0.6, 2.25), 2.6, 0.45, fc="#8a939f", ec="none"))
    ax.add_patch(Rectangle((3.1, 2.0), 0.6, 1.0, fc=AMBER, ec=NAVY, lw=1.2))
    ax.add_patch(Rectangle((2.9, 2.25), 0.25, 0.5, fc=GRAY, ec="none"))
    chu(ax, 0.6, 3.5, "Dây vào", co=11, mau=GRAY, dam=True)
    mui_ten(ax, (1.2, 3.25), (1.6, 2.7), GRAY)
    chu(ax, 4.6, 3.45, "Đầu cáp chống nổ", co=11, mau=NAVY, dam=True)
    mui_ten(ax, (4.9, 3.3), (3.5, 2.85), NAVY)
    chu(ax, 4.6, 0.9, "Vòng đệm kín ở chỗ vào dây", co=11, mau=NAVY, dam=True)
    mui_ten(ax, (4.9, 1.15), (3.05, 2.25), NAVY)
    chu(ax, 0.6, 0.9, "Mối nối phải khít,\nkhông để hở", co=11, mau=GRAY)
    m.chan_trang(fig, CHU_MINH_HOA)
    m.luu(fig, THU_MUC, "dau-cap-chong-no-lap-kin-dung-cach-tren-den-20w.jpg")


if __name__ == "__main__":
    loi = []
    # 01/12/2026: chi con 3 so do, bang. Cac anh san pham, khong gian da thay bang anh that (ghep_anh_that.py);
    # anh_1, 3-9, 12 la ban ve cu, khong chay lai (se ghi de anh that).
    for f in (anh_2, anh_10, anh_11):
        try:
            f()
        except SystemExit as e:
            loi.append("%s: %s" % (f.__name__, e))
    print("\n".join(loi) if loi else "Xong 3 so do.")
    plt.close("all")

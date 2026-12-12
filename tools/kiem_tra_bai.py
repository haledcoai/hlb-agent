"""Kiem tra loi co hoc cua bai viet (file .md co phan A, B, C) truoc khi dua ban nhap len website.

Cach dung:
  python tools/kiem_tra_bai.py <file_bai.md>
  python tools/kiem_tra_bai.py <file_bai.md> --gon      # chi in LOI, CANH BAO va mot dong tom tat (agent danh gia dung)
  python tools/kiem_tra_bai.py <file_bai.md> --csv du_lieu_san_pham_HLB_26-10-2026.csv
  python tools/kiem_tra_bai.py --tra 16.500             # tra CSV: model, quang thong, gia, cong suat; dem so dong khop
  python tools/kiem_tra_bai.py --cap-nhat-quy-tac       # ghi lai ma file goc vao cham_chung.md sau khi da cap nhat file nay
  python tools/kiem_tra_bai.py --cap-nhat-quy-tac --danh-muc   # tuong tu cho cham_danh_muc.md

Chi bat loi may kiem tra duoc: dau gach, emoji, tu cam, link, do dai SEO, dinh dang so,
doi chieu so lieu voi file CSV san pham, ma tieu chuan voi tieu_chuan_da_kiem.csv,
heading voi outline da chot va doan trung voi bai top SERP (tools/nghien_cuu.py). Chat luong noi dung do agent danh-gia-noi-dung (bai blog) hoac danh-gia-danh-muc (DM_*.md) danh gia.
Ma thoat: 0 = khong co LOI, 1 = co LOI can sua, 2 = file sai cau truc.

File DM_<slug>.md (noi dung danh muc, Agent Danh muc, viet_danh_muc.md) kiem theo che do danh muc: khong co H1,
phan B chia [KHỐI TRÊN] / [KHỐI DƯỚI], khoi tren 80-150 tu co tu khoa chinh, model nhac trong bai phai thuoc danh muc
(nghien_cuu/DM_<slug>/san_pham.json do tools/danh_muc.py doc ghi), link noi bo 2-6, khong link ve chinh danh muc.
"""
import argparse
import csv
import datetime
import glob
import hashlib
import json
import os
import re
import sys
import unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import duong_dan  # noqa: E402
import nghien_cuu  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QUY_TAC = os.path.join(ROOT, "cham_chung.md")
# Tu 08/12/2026 file 1 la quy tac chung (blog va danh muc), viet_blog/ chi phan rieng cua blog
NGUON_QUY_TAC = ("1_Project_Instructions_HLB.md", "viet_blog/nghien_cuu.md", "viet_blog/viet.md",
                 "2_Knowledge_Du_lieu_tham_chieu_HLB.md")
# Tu 08/12/2026 quy_tac_cham_danh_muc.md gop vao cham_danh_muc.md
QUY_TAC_DM = os.path.join(ROOT, "cham_danh_muc.md")
NGUON_QUY_TAC_DM = ("1_Project_Instructions_HLB.md", "viet_danh_muc.md", "2_Knowledge_Du_lieu_tham_chieu_HLB.md")
DA_KIEM = os.path.join(ROOT, ".danh_gia", "_da_kiem.json")
SITE_HOST = "denlednhaxuongcaocap.com"
HOTLINES = {"0967569588", "02437918122"}

LINK = re.compile(r"\[([^\]]+)\]\((https?://[^)\s]+)\)")
KHOI_TREN, KHOI_DUOI = "[KHỐI TRÊN]", "[KHỐI DƯỚI]"
DM = False  # file DM_*.md: che do danh muc (dat trong main)
LOAI_BO = {}  # anh nguoi dung bam "Loai bo anh" tren bang (anh/<bai>/anh.json, trang_thai loai_bo): ten file -> muc
PLACEHOLDER = re.compile(r"\[(CẦN BỔ SUNG|CẦN KIỂM TRA|CHỜ XÁC NHẬN|LINK|ẢNH)[^\]]*\]")
IMAGE = re.compile(r"\[ẢNH:([^\]]*)\]")
BAO_NGUON = re.compile(r"\btrang (?:sản phẩm |hãng |bán hàng )?(?:ghi|không ghi|cho biết|đăng|không đăng)\b|\b(?:theo|trên) trang (?:sản phẩm|hãng|bán hàng|nhà cung cấp|của|là)|\bhãng (?:chưa|không) công bố\b")
# Hang khac HLB hay gap trong bai so sanh, toplist (bao hanh cua ho khong theo chinh sach 2 nam cua HLB)
HANG_KHAC = re.compile(r"\b(philips|rạng đông|điện quang|duhal|mpe|paragon|potech|benwei|athaco|polyled|crown extra|kingled|nanoco|hasoco|osram|panasonic|opple)\b")
EMOJI = re.compile("[\U0001F000-\U0001FAFF☀-➿️‍]")

# Khong link toi cac domain nay (file 1 muc 3, muc 5; Knowledge 9.3)
BANNED_DOMAINS = ("haledco.com", "philips.", "signify.com", "rangdong", "dienquang",
                  "shopee.", "lazada.", "tiki.vn", "sendo.vn")
GENERIC_ANCHOR = ("tại đây", "xem thêm", "click", "bấm vào", "link này")

# Tu tuyet doi (file 1 muc 6.3, Knowledge 8.4)
ABSOLUTE = ["100%", "duy nhất", r"số 1(?![\d.,])", "hoàn hảo", "tốt nhất", "rẻ nhất", "hot nhất",
            "hàng đầu", "vượt trội", "siêu sáng", "đứng đầu"]

# Cum van mau kieu AI (Knowledge 8.4)
AI_PHRASES = [
    "trong thời đại công nghệ", r"(^|[.!?]\s+)ngày nay", r"hiện nay,.*ngày càng phổ biến",
    "không còn xa lạ", "bạn đang băn khoăn", "bài viết dưới đây sẽ giúp",
    "trong bài viết này", "đóng vai trò quan trọng", "không thể phủ nhận", "có thể nói",
    "đáng chú ý là", "một cách hiệu quả", "đáp ứng mọi nhu cầu", "giải pháp tối ưu",
    "lựa chọn hàng đầu", "nâng tầm", "trải nghiệm tuyệt vời", "xu hướng tất yếu", "chìa khóa",
    "bí quyết", "khám phá", "tất tần tật",
]

# Bo giong van 01/12/2026 (1_Project_Instructions_HLB.md muc 6): LOI chan dang, CANH BAO de agent cham xem ngu canh
GIONG_LOI = {
    r"quý khách": "Không gọi \"quý khách\", dùng \"bạn\" hoặc \"khách hàng\"",
    r"hlb chúng tôi": "Không viết \"HLB chúng tôi\", chọn \"HLB\" hoặc \"chúng tôi\"",
    r"chắc chắn rồi": "Không mở câu trả lời bằng \"Chắc chắn rồi\", dùng \"Có. ...\" hoặc \"Không. ...\"",
    r"trong thời đại ngày nay": "Câu mở sáo rỗng, vào thẳng nhu cầu hoặc định nghĩa",
}
GIONG_CANH_BAO = {
    r"khá tốt|tương đối (tốt|bền|ổn|sáng|cao)": "Từ làm yếu sản phẩm, nêu thông số đạt được",
    r"cao cấp|nổi trội": "Tính từ quảng cáo, gắn với thông số hoặc căn cứ, hoặc bỏ",
    r"(trên|dưới|từ|hơn)\s*[<>≤≥]": "Lặp ký hiệu với chữ, viết \"trên 35.000 giờ\" (Knowledge 8.3)",
}

# Cau quang cao chua kiem chung tren website (Knowledge muc 5)
UNVERIFIED = {
    r"70\s*%.{0,20}điện(?![^.\n]{0,80}so với)": "\"tiết kiệm 70% điện\" phải ghi kèm so với đèn nào (ví dụ đèn cao áp, huỳnh quang cùng độ sáng)",
    r"làm mát.{0,20}30\s*%": "\"tăng hiệu quả làm mát 30%\" không có nguồn",
    r"chiếu sáng liên tục quá 10": "câu \"không nên chiếu sáng quá 10 tiếng\" mâu thuẫn thực tế",
    r"trong vòng tuần": "\"đổi trả trong vòng tuần\" thiếu số ngày",
    r"graphene|tcplus": "công nghệ tản nhiệt chưa có tài liệu, chỉ nêu dạng \"theo công bố trên trang sản phẩm\"",
}

# Vai tro thuong hieu (Knowledge muc 1)
BRAND_ROLE = {
    r"hlb\s+(tự\s+)?(sản xuất|lắp ráp)": "HLB phân phối đèn LED nhiều thương hiệu, không viết \"HLB sản xuất\"",
    r"(hlb|chúng tôi)\s+là\s+(nhà|đơn vị|công ty|hãng)\s+sản xuất": "HLB là đơn vị phân phối, không phải nhà sản xuất",
    r"(do|của)\s+(hlb|chúng tôi)\s+(tự\s+)?(sản xuất|lắp ráp)": "HLB là đơn vị phân phối, không sản xuất, không lắp ráp",
    r"(xưởng|nhà máy)\s+(sản xuất\s+)?(của|thuộc)\s+(hlb|chúng tôi)": "HLB là đơn vị phân phối, không có xưởng, nhà máy",
    r"nhà máy của (chúng tôi|hlb)": "HLB là đơn vị phân phối, không có nhà máy",
    r"chúng tôi (tự\s+)?(sản xuất|lắp ráp)": "HLB là đơn vị phân phối, không sản xuất, không lắp ráp",
    r"hlb.{0,40}(từ|năm|thành lập|ra đời)\s*(năm\s*)?2011": "mốc 2011 là của HALEDCO, HLB phân phối từ 2018",
    r"\d+\s+năm kinh nghiệm": "không tự tính số năm kinh nghiệm, ghi năm bắt đầu",
    r"haledco\.com": "không nhắc hoặc link haledco.com",
}

# HALEDCO la don vi san xuat va phan phoi (nhac lai 26/10/2026): "den do HALEDCO san xuat" la dung.
# 11/11/2026: bo khai niem "dong cao cap". 08/12/2026: model chi co ten dong la den HLB phan phoi, lap rap tai nha may HALEDCO.
BRAND_ROLE_WARN = {
    r"\bdòng\s+(đèn\s+)?(led\s+)?(nhà xưởng\s+)?cao cấp":
        "không dùng \"dòng cao cấp\" (người dùng chốt 11/11/2026): gọi theo tên dòng BUFO, B-series, B8 DX (HLB phân phối, lắp ráp tại nhà máy HALEDCO)",
}

# Thuat ngu thong nhat (Knowledge muc 7)
TERMS = {
    "cos phi": "hệ số công suất (PF)", "rửa sáng": "chiếu sáng phủ đều", "mạnh mẽ": "chiếu sáng mạnh",
    # 07/12/2026 (nguoi dung chot): thuat ngu chuan cho lm/W la "hieu suat phat quang"
    "hiệu suất chiếu sáng": "hiệu suất phát quang", "hiệu quả phát sáng": "hiệu suất phát quang",
    "cường độ sáng": "độ rọi", "nguồn led": "driver (bộ nguồn)", "nguồn đèn": "driver (bộ nguồn)",
    "góc mở": "góc chiếu", "độ trung thực màu": "chỉ số hoàn màu (Ra)",
    "chỉ số chống nước": "cấp bảo vệ IP",
}

# Cau noi toi da 2 lan moi kieu (file 1 muc 6.3)
CONNECTORS = {
    "Điều này": r"\bđiều này\b", "Ngoài ra": r"\bngoài ra\b", "Bên cạnh đó": r"\bbên cạnh đó\b",
    "Không chỉ... mà còn": r"\bkhông chỉ\b.*\bmà còn\b", "Việc... (đầu câu)": r"(^|[.!?]\s+)việc\s",
}

# Dinh dang so (Knowledge 8.3)
NUMBER_RULES = [
    (re.compile(r"\b\d+ W\b(?!/)"),"công suất viết liền, ví dụ 100W"),
    (re.compile(r"\b\d{4} K\b"), "nhiệt độ màu viết liền, ví dụ 6500K"),
    (re.compile(r"(?<![\d.\w])\d+\.\d{1,2}(?![\d.])"), "số thập phân dùng dấu phẩy, ví dụ 0,98"),
    (re.compile(r"(?<![\d.,/\w-])\d{5,}(?![\d.,])\s*(lm|giờ|đồng|lux|m²)"), "hàng nghìn dùng dấu chấm, ví dụ 19.500 lm"),
    (re.compile(r"(?<![\d.,])\d{1,3},\d{3}(?![\d,])"), "nếu là hàng nghìn thì dùng dấu chấm (1.200), dấu phẩy chỉ cho thập phân"),
    (re.compile(r"\d\s+-\s+\d"), "khoảng giá trị dùng hyphen không dấu cách, ví dụ 6-8 m"),
    (re.compile(r"\d(lm/W|lm|lux)\b"), "đơn vị có dấu cách, ví dụ 130 lm/W, 300 lux"),
]


class Report:
    def __init__(self):
        self.items = {"LỖI": [], "CẢNH BÁO": [], "THÔNG TIN": []}

    def add(self, level, line, msg):
        self.items[level].append((line, msg))

    def error(self, line, msg):
        self.add("LỖI", line, msg)

    def warn(self, line, msg):
        self.add("CẢNH BÁO", line, msg)

    def info(self, line, msg):
        self.add("THÔNG TIN", line, msg)


def no_accent(text):
    text = text.replace("đ", "d").replace("Đ", "D")
    text = unicodedata.normalize("NFD", text)
    return "".join(c for c in text if unicodedata.category(c) != "Mn")


def norm(text):
    return re.sub(r"\s+", " ", text.lower()).strip()


def to_int(num):
    return int(re.sub(r"[.,\s]", "", num))


def short(text, n=70):
    text = text.strip()
    return text if len(text) <= n else text[:n] + "..."


# ---------- Doc file bai viet ----------

def parse(path):
    with open(path, encoding="utf-8") as f:
        # NFC: chu dang to hop (NFD, thuong gap khi dan tu web, macOS) lam regex tu cam, [CAN BO SUNG] khong khop
        lines = unicodedata.normalize("NFC", f.read()).splitlines()
    sections, current = {}, None
    for no, line in enumerate(lines, 1):
        m = re.match(r"^# ([ABC])\.", line)
        if m:
            current = m.group(1)
            sections[current] = []
        elif current:
            sections[current].append((no, line))
    return sections


def seo_fields(section_a):
    seo = {}
    for no, line in section_a:
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 2 and cells[0] not in ("Trường", "") and not set(cells[0]) <= set("-: "):
            seo[cells[0]] = (no, cells[1])
    return seo


def strip_markup(text):
    text = PLACEHOLDER.sub(" ", text)
    text = LINK.sub(r"\1", text)
    return re.sub(r"[*`#|]", " ", text)


# ---------- Cac nhom kiem tra ----------

def check_text(rep, lines):
    """Dau gach, emoji, tu cam, thuat ngu, so dien thoai. Ap dung cho phan A va B."""
    for no, line in lines:
        if "—" in line or "–" in line:
            rep.error(no, "Có em dash/en dash, thay bằng dấu phẩy, dấu chấm hoặc hyphen (-): " + short(line))
        if EMOJI.search(line):
            rep.error(no, "Có emoji: " + short(line))
        text = norm(strip_markup(line))
        for pat in ABSOLUTE:
            m = re.search(pat, text)
            if m:
                rep.error(no, "Từ tuyệt đối \"%s\": %s" % (m.group(0), short(line)))
        for pat in AI_PHRASES:
            m = re.search(pat, text)
            if m:
                rep.error(no, "Cụm văn mẫu kiểu AI \"%s\": %s" % (m.group(0).strip(" .!?"), short(line)))
        # Viet nhu bai tu van, khong nhu ban tong hop nguon (nguoi dung chot 11/12/2026, file 1 muc 7.1)
        m = BAO_NGUON.search(norm(strip_markup(IMAGE.sub("", line))))
        if m:
            rep.error(no, "Văn báo nguồn \"%s\": viết thẳng thông số, nguồn để phần C (file 1 mục 7.1): %s" % (m.group(0), short(line)))
        for pat, why in GIONG_LOI.items():
            m = re.search(pat, text)
            if m:
                rep.error(no, "Giọng văn \"%s\": %s" % (m.group(0), why))
        for pat, why in GIONG_CANH_BAO.items():
            m = re.search(pat, text)
            if m:
                rep.warn(no, "Giọng văn \"%s\": %s: %s" % (m.group(0), why, short(line)))
        for pat, why in UNVERIFIED.items():
            if re.search(pat, text):
                rep.error(no, "Câu quảng cáo chưa kiểm chứng (Knowledge mục 5), %s" % why)
        for pat, why in BRAND_ROLE.items():
            if re.search(pat, norm(line)):
                rep.error(no, "Sai vai trò thương hiệu: %s" % why)
        for pat, why in BRAND_ROLE_WARN.items():
            if re.search(pat, norm(line)):
                rep.error(no, "Sai cách gọi dòng sản phẩm: %s" % why)
        for bad, good in TERMS.items():
            if bad in text:
                rep.warn(no, "Thuật ngữ \"%s\" nên thống nhất thành \"%s\"" % (bad, good))
        # Thoi han bao hanh da xac nhan: 2 nam (24 thang). Philips theo tung model tren signify.com (Knowledge muc 1)
        for m in re.finditer(r"(bảo hành|bh)\D{0,20}?(\d+)\s*(năm|tháng)", text):
            months = int(m.group(2)) * (12 if m.group(3) == "năm" else 1)
            if months != 24:
                msg = "Thời hạn bảo hành \"%s\" khác 2 năm đã xác nhận (Knowledge mục 1)" % m.group(0)
                if HANG_KHAC.search(text):  # bao hanh cua hang khac HLB (chot 11/12/2026): chi canh bao, kiem theo trang hang
                    rep.warn(no, msg + ", câu nói về hãng khác thì kiểm theo trang hãng")
                elif "philips" in text:
                    rep.warn(no, msg + ", Philips thì kiểm tra theo model trên signify.com")
                else:
                    rep.error(no, msg)
        if "philips" in text and re.search(r"(bảo hành|bh).{0,20}24 tháng", text):
            rep.warn(no, "Philips bảo hành theo từng model, không viết chung 24 tháng")
        for m in re.finditer(r"(?<![\d,.])0[\d .]{8,13}\d(?![\d,])", line):
            digits = re.sub(r"\D", "", m.group(0))
            if len(digits) in (10, 11) and digits not in HOTLINES:
                rep.error(no, "Số điện thoại %s không phải hotline đã xác nhận (0967569588, 02437 918 122)" % m.group(0).strip())


def check_connectors(rep, body):
    text = norm(" ".join(strip_markup(l) for _, l in body))
    sentences = re.split(r"(?<=[.!?])\s+", text)
    for name, pat in CONNECTORS.items():
        n = sum(1 for s in sentences if re.search(pat, s))
        if n > 2:
            rep.warn(None, "Câu nối \"%s\" dùng %d lần, tối đa 1-2 lần mỗi bài" % (name, n))


def check_numbers(rep, body):
    for no, line in body:
        text = LINK.sub(r"\1", PLACEHOLDER.sub(" ", line))
        if re.match(r"^#{1,4} ", line):
            continue
        for pat, why in NUMBER_RULES:
            m = pat.search(text)
            if m:
                rep.warn(no, "Định dạng số \"%s\": %s" % (m.group(0).strip(), why))


def check_structure(rep, body):
    h1 = [(no, l) for no, l in body if re.match(r"^# ", l)]
    if DM:
        if h1:
            rep.error(h1[0][0], "Nội dung danh mục không có H1 (theme tự hiện tên danh mục làm H1), heading bắt đầu từ H2")
    elif len(h1) != 1:
        rep.error(h1[1][0] if len(h1) > 1 else None, "Phần B phải có đúng 1 H1, đang có %d" % len(h1))
    prev, h3_children, last_h3 = 1, {}, None
    for no, line in body:
        m = re.match(r"^(#{1,6}) ", line)
        if not m:
            continue
        level = len(m.group(1))
        if level > prev + 1:
            rep.error(no, "Nhảy cấp heading từ H%d xuống H%d: %s" % (prev, level, short(line)))
        if level > 4:
            rep.error(no, "Không dùng heading cấp H%d" % level)
        if level == 3:
            last_h3 = no
            h3_children[no] = 0
        elif level == 4 and last_h3:
            h3_children[last_h3] += 1
        elif level <= 2:
            last_h3 = None
        prev = level
    for no, n in h3_children.items():
        if n == 1:
            rep.warn(no, "H3 này chỉ có 1 H4, H4 chỉ dùng khi có từ 2 ý con trở lên")

    # Bang toi da 5 cot. Do dai doan, cau: check_trinh_bay (nguoi dung chot 28/10/2026 tinh theo dong, thay "2-4 cau")
    for no, line in body:
        s = line.strip()
        if s.startswith("|"):
            cells = s.strip("|").split("|")
            if len(cells) > 5 and not re.fullmatch(r"\|[\s:|-]+\|", s):
                rep.error(no, "Bảng có %d cột, tối đa 5 cột để đọc được trên điện thoại" % len(cells))


# ---------- Trinh bay (nguoi dung chot 28/10/2026, blog va danh muc) ----------

CAU_DAI = 35       # cau tot nhat khoang 20 tu, tu 35 tu canh bao
DOAN_TOI_DA = 80   # doan tot nhat 2,5-3 dong (khoang 50-70 tu), toi da 4 dong (khoang 80 tu)
SAPO = (40, 80)    # doan mo dau 2,5-3 dong
FAQ_H = re.compile(r"câu hỏi thường gặp|hỏi đáp|\bfaq\b", re.I)


def doan_van(lines):
    """Gom dong thanh doan van: [(dong dau, van ban)], bo heading, bang, danh sach, anh, placeholder dung rieng."""
    out, cur, start = [], [], None
    for no, line in lines:
        s = line.strip()
        if not s or s == "---" or s.startswith("|") or re.match(r"^(#{1,6} |- |\* |\d+\. )", s) \
                or IMAGE.search(s) or PLACEHOLDER.fullmatch(s) or s.strip("*") in (KHOI_TREN, KHOI_DUOI):
            if cur:
                out.append((start, " ".join(cur)))
            cur, start = [], None
            continue
        if not cur:
            start = no
        cur.append(s)
    if cur:
        out.append((start, " ".join(cur)))
    return out


def cau(text):
    return [c.strip() for c in re.split(r"(?<=[.!?])\s+", strip_markup(text)) if len(c.strip()) > 3]


def muc_h2(body):
    """Chia phan B theo H2: [(dong, tieu de, [(no, line) trong muc])]."""
    out = []
    for no, line in body:
        m = re.match(r"^## (.+?)\s*$", line)
        if m:
            out.append((no, m.group(1), []))
        elif out:
            out[-1][2].append((no, line))
    return out


def doc_loai_bo(article):
    """Anh trang_thai loai_bo trong anh/<ten bai>/anh.json: {ten file: muc chua anh}."""
    p = os.path.join(ROOT, "anh", os.path.splitext(os.path.basename(article))[0], "anh.json")
    try:
        with open(p, encoding="utf-8") as f:
            ds = json.load(f).get("anh", [])
    except (OSError, ValueError):
        return {}
    return {a["ten"]: a.get("muc", "") for a in ds if a.get("trang_thai") == "loai_bo"}


def check_trinh_bay(rep, body, kw):
    kwn = norm(kw) if kw else ""
    phan = khoi(body)[0] if DM else body
    if not DM:
        h1 = next((i for i, (_, l) in enumerate(body) if re.match(r"^# ", l)), None)
        phan = body[h1 + 1:] if h1 is not None else body
        phan = phan[:next((i for i, (_, l) in enumerate(phan) if re.match(r"^## ", l)), len(phan))]
    doan = doan_van(phan)
    # Sapo: tu khoa chinh o cau dau tien, 2,5-3 dong
    if doan and kwn:
        no, text = doan[0]
        dau = cau(text)[:1]
        if dau and kwn not in norm(dau[0]):
            rep.error(no, "Câu đầu tiên của đoạn mở đầu (sapo) phải có từ khóa chính \"%s\"" % kw)
        n = len(norm(strip_markup(text)).split())
        if not SAPO[0] <= n <= SAPO[1]:
            rep.warn(no, "Đoạn mở đầu (sapo) có %d từ, tốt nhất 2,5-3 dòng (khoảng %d-%d từ)" % (n, SAPO[0], SAPO[1]))
    # Cau, doan
    dai = []
    for no, text in doan_van(body):
        n = len(norm(strip_markup(text)).split())
        if n > DOAN_TOI_DA:
            rep.warn(no, "Đoạn văn %d từ (quá 4 dòng), ngắt thành đoạn 2,5-3 dòng: %s" % (n, short(text)))
        dai += [(no, c) for c in cau(text) if len(c.split()) >= CAU_DAI]
    for no, c in dai[:8]:
        rep.warn(no, "Câu %d từ, nên 15-30 từ, ngắt câu: %s" % (len(c.split()), short(c)))
    if len(dai) > 8:
        rep.warn(None, "Còn %d câu dài từ %d từ khác" % (len(dai) - 8, CAU_DAI))
    # In dam y chinh
    if not any(re.search(r"\*\*[^*\[]+\*\*", l) for _, l in body):
        rep.warn(None, "Bài không có chỗ in đậm: in đậm ý chính, từ khóa cần nhấn khi liệt kê, nhấn mạnh")
    # Anh: H2 khong co H3 can 1 anh; H2 co H3 thi moi H3 uu tien 1 anh. Bo FAQ va muc ket bai (H2 cuoi)
    # Anh nguoi dung da chu dong loai bo (nut "Loai bo anh", chot 25/11/2026): muc do khong bao thieu anh,
    # du dong [ANH] con hay da bi xoa khoi bai
    da_loai = {norm(v) for v in LOAI_BO.values() if v}
    co_anh = lambda ten, ls: norm(ten) in da_loai or any(IMAGE.search(l) for _, l in ls)
    if LOAI_BO:
        rep.info(None, "Ảnh người dùng đã loại bỏ (không chèn khi đăng nháp, không tính thiếu ảnh): " + ", ".join(sorted(LOAI_BO)))
    muc = muc_h2(khoi(body)[1] if DM else body)
    # 07/12/2026 (nguoi dung chot): FAQ la H2 cuoi bai, ket bai la H2 ngay truoc FAQ (khong co FAQ thi H2 cuoi)
    i_faq = [i for i, (_, ten, _) in enumerate(muc) if FAQ_H.search(ten)]
    # Bai cu (truoc 07/12/2026) co FAQ dung truoc ket bai: ket bai van la H2 cuoi, chi canh bao thu tu
    i_ket = (i_faq[0] - 1) if i_faq and i_faq[-1] == len(muc) - 1 else len(muc) - 1
    thieu_h3 = []
    for i, (no, ten, lines) in enumerate(muc):
        if FAQ_H.search(ten) or i == i_ket:
            continue
        h3 = [j for j, (_, l) in enumerate(lines) if re.match(r"^### ", l)]
        if not h3:
            if not co_anh(ten, lines):
                rep.warn(no, "H2 \"%s\" chưa có ảnh (H2 không có H3 cần ít nhất 1 ảnh)" % short(ten, 50))
            continue
        for k, j in enumerate(h3):
            doan_h3 = lines[j:h3[k + 1] if k + 1 < len(h3) else len(lines)]
            if not co_anh(lines[j][1][4:].strip(), doan_h3):
                thieu_h3.append(lines[j][1][4:].strip())
    if thieu_h3:
        rep.info(None, "H3 chưa có ảnh (ưu tiên mỗi H3 một ảnh): " + "; ".join(short(t, 40) for t in thieu_h3))
    # Ket bai: H2 ngay truoc FAQ (FAQ la H2 cuoi, chot 07/12/2026), tom tat, danh gia, co tu khoa chinh, co CTA
    if muc:
        if i_faq and i_faq[-1] != len(muc) - 1:
            rep.warn(muc[i_faq[-1]][0], "FAQ phải là H2 cuối bài, kết bài đặt ngay trước FAQ (người dùng chốt 07/12/2026)")
        if i_ket < 0:
            rep.warn(muc[0][0], "Không thấy H2 kết bài trước FAQ (kết bài tóm tắt, đánh giá, kèm lời kêu gọi hành động)")
        else:
            no, ten, lines = muc[i_ket]
            text = " ".join(l for _, l in lines)
            if kwn and kwn not in norm(strip_markup(ten + " " + text)):
                rep.warn(no, "Kết bài chưa có từ khóa chính \"%s\"" % kw)
            if not re.search(r"0967\s?569\s?588|/lien-he/", text):
                rep.warn(no, "Kết bài chưa có lời kêu gọi hành động (hotline 0967569588 hoặc link trang Liên hệ)")


def check_links(rep, body):
    internal, external, seen_url, seen_anchor = [], [], {}, {}
    for no, line in body:
        for anchor, url in LINK.findall(line):
            host = re.sub(r"^https?://(www\.)?", "", url).split("/")[0].lower()
            low = url.lower()
            if any(d in low for d in BANNED_DOMAINS):
                rep.error(no, "Link bị cấm (haledco.com, website hãng đèn hoặc cửa hàng): " + url)
            if norm(anchor) in GENERIC_ANCHOR:
                rep.error(no, "Anchor chung chung \"%s\", cần mô tả đúng trang đích" % anchor)
            if url in seen_url:
                rep.error(no, "URL đã link ở dòng %d, mỗi URL chỉ link 1 lần: %s" % (seen_url[url], url))
            seen_url.setdefault(url, no)
            key = norm(anchor)
            if key in seen_anchor and seen_anchor[key] != url:
                rep.error(no, "Anchor \"%s\" đã dùng cho URL khác" % anchor)
            seen_anchor.setdefault(key, url)
            if host.endswith(SITE_HOST):
                internal.append(url)
            else:
                external.append(url)

    for url in sorted(set(external)):
        host = re.sub(r"^https?://(www\.)?", "", url).split("/")[0].lower()
        if not re.search(r"\.(gov|gov\.vn|edu|edu\.vn|int|org)$|(^|\.)(iec\.ch|iso\.org|tcvn\.gov\.vn|cie\.co\.at)$", host):
            rep.warn(None, "Link ngoài %s không phải nguồn có thẩm quyền (cơ quan nhà nước, tổ chức tiêu chuẩn, hiệp hội), "
                           "kiểm tra lại hoặc bỏ (Knowledge 9.3)" % host)
    if MANG:
        check_urls_live(rep, sorted(set(internal) | set(external)))

    content = [u for u in set(internal) if "/lien-he/" not in u]
    if DM:
        check_links_dm(rep, content, external, internal)
        return
    category = [u for u in content if re.search(r"/den-led-nha-xuong-\d+w/", u)]
    if not 3 <= len(content) <= 5:
        rep.error(None, "Link nội bộ (không tính trang Liên hệ ở CTA): %d, cần 3-5" % len(content))
    if not 1 <= len(category) <= 3:
        rep.error(None, "Link về trang danh mục sản phẩm: %d, cần 1-3" % len(category))
    if len(set(external)) > 3:
        rep.error(None, "Link ngoài: %d, tối đa 3" % len(set(external)))
    rep.info(None, "Link nội bộ %d (danh mục %d), link ngoài %d, link CTA Liên hệ %d"
             % (len(content), len(category), len(set(external)), len(set(internal)) - len(content)))


LINK_DM = None  # link chinh danh muc cua bai DM (doc tu phan A)


def check_links_dm(rep, content, external, internal):
    """Danh muc: 2-6 link noi bo (bai blog lien quan, danh muc cong suat gan), khong link ve chinh danh muc."""
    if LINK_DM:
        tu_than = [u for u in content if u.rstrip("/") == LINK_DM.rstrip("/")]
        if tu_than:
            rep.error(None, "Link về chính danh mục này (%s), bỏ link" % tu_than[0])
    if not 2 <= len(content) <= 6:
        rep.error(None, "Link nội bộ (không tính trang Liên hệ): %d, nội dung danh mục cần 2-6" % len(content))
    if len(set(external)) > 2:
        rep.error(None, "Link ngoài: %d, nội dung danh mục tối đa 2" % len(set(external)))
    rep.info(None, "Link nội bộ %d, link ngoài %d, link CTA Liên hệ %d"
             % (len(content), len(set(external)), len(set(internal)) - len(content)))


MANG = True  # tat bang --khong-mang


def check_urls_live(rep, urls):
    """Mo tung link: 404/410 la LOI (link doan, bai da xoa), chuyen huong sang trang khac la CANH BAO."""
    import urllib.error
    import urllib.request
    loi_mang = []
    for url in urls:
        req = urllib.request.Request(url, headers={"User-Agent": "HLB-kiem-tra/1.0"})
        try:
            with urllib.request.urlopen(req, timeout=5) as r:
                final = r.geturl()
            if final.rstrip("/") != url.rstrip("/"):
                rep.warn(None, "Link %s chuyển hướng sang %s, dùng URL đích" % (url, final))
        except urllib.error.HTTPError as e:
            if e.code in (404, 410):
                rep.error(None, "Link không tồn tại (HTTP %d): %s. Không tự ghép URL, dùng URL đã mở được "
                                "hoặc [LINK: tên trang]" % (e.code, url))
            else:
                loi_mang.append("%s (HTTP %d)" % (url, e.code))
        except (urllib.error.URLError, OSError) as e:
            loi_mang.append(url)
    if loi_mang:
        rep.info(None, "Chưa mở được để kiểm tra link: " + ", ".join(loi_mang))


def check_images(rep, body, slug=""):
    goc_slug = re.sub(r"-\d+$", "", slug)
    for no, line in body:
        for m in IMAGE.finditer(line):
            parts = {}
            for p in m.group(1).split("|"):
                k, _, v = p.partition(":")
                parts[k.strip().lower()] = v.strip()
            alt = parts.get("alt", "")
            name = parts.get("tên file", "")
            if not alt:
                rep.error(no, "Ảnh thiếu alt text")
            elif len(alt) > 125:
                rep.error(no, "Alt text dài %d ký tự, tối đa 125" % len(alt))
            mo_ta = m.group(1).split("|")[0].strip()
            if any(t[:1].islower() for t in (mo_ta, alt) if t):
                rep.warn(no, "Mô tả hoặc alt ảnh viết thường chữ đầu, nên viết hoa như câu chú thích (Knowledge 9.5)")
            if not name:
                rep.warn(no, "Ảnh thiếu tên file gợi ý")
            elif not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*\.jpg", name):
                rep.warn(no, "Tên file ảnh \"%s\" nên không dấu, chữ thường, nối bằng hyphen, đuôi .jpg (Knowledge 9.5)" % name)
            if name and goc_slug and re.sub(r"-\d+$", "", name[:-4] if name.endswith(".jpg") else name) == goc_slug:
                rep.error(no, "Tên ảnh \"%s\" trùng slug bài, WordPress có thể chuyển hướng link bài sang ảnh. "
                              "Thêm từ mô tả nội dung ảnh (Knowledge 9.5)" % name)


def check_seo(rep, seo, body):
    def field(name):
        return seo.get(name, (None, ""))

    kw_no, kw = field("Focus keyword")
    if not kw:
        rep.error(None, "Phần A thiếu Focus keyword")
        return
    kwn = norm(kw)
    if DM:
        return check_seo_dm(rep, seo, body, kw, kwn)
    if re.fullmatch(r"đèn led nhà xưởng( [a-zà-ỹđ ]+)? \d+\s?w", kwn):
        rep.warn(kw_no, "Từ khóa chính \"%s\" trùng kiểu từ khóa của trang danh mục công suất, bài blog dễ cạnh tranh "
                        "với trang danh mục (Knowledge 9.1). Chỉ viết khi intent khác rõ (giá, cách chọn, so sánh)" % kw)

    no, title = field("SEO title")
    if not title:
        rep.error(None, "Phần A thiếu SEO title")
    else:
        check_do_dai(rep, no, "SEO title", title)
        if kwn not in norm(title):
            rep.error(no, "SEO title không chứa từ khóa chính \"%s\"" % kw)

    no, meta = field("Meta description")
    if not meta:
        rep.error(None, "Phần A thiếu Meta description")
    else:
        check_meta(rep, no, meta, kwn)

    no, slug_raw = field("Slug")
    slug = slug_raw.split(" ")[0] if slug_raw else ""
    if not slug:
        rep.error(None, "Phần A thiếu Slug")
    else:
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", slug):
            rep.error(no, "Slug \"%s\" phải không dấu, chữ thường, nối bằng hyphen" % slug)
        if not 3 <= len(slug.split("-")) <= 6:
            rep.warn(no, "Slug có %d từ, nên 3-6 từ" % len(slug.split("-")))
        if re.search(r"20\d\d", slug):
            rep.warn(no, "Slug không gắn năm")
        kw_words = no_accent(kwn).split()
        if len(kw_words) > 6:
            # Tu khoa tren 6 tu khong vua slug 3-6 tu: slug lay cac tu loi cua tu khoa, giu dung thu tu (Knowledge 9.4)
            it = iter(kw_words)
            if not all(w in it for w in slug.split("-")):
                rep.warn(no, "Slug phải gồm các từ lõi của từ khóa chính, đúng thứ tự (từ khóa có %d từ)" % len(kw_words))
        elif "-".join(kw_words) not in slug:
            rep.warn(no, "Slug không chứa từ khóa chính%s" % (" (đã ghi giữ URL cũ)" if "giữ" in slug_raw else ""))

    no, excerpt = field("Excerpt")
    if excerpt and len(excerpt) >= 200:
        rep.error(no, "Excerpt dài %d ký tự, cần dưới 200" % len(excerpt))
    if excerpt and excerpt == meta:
        rep.error(no, "Excerpt trùng nguyên văn meta description")
    no, tags = field("Tag")
    n_tags = len([t for t in tags.split(",") if t.strip()])
    if not 3 <= n_tags <= 5:
        rep.warn(no, "Có %d tag, cần 3-5" % n_tags)
    if not field("Category")[1]:
        rep.warn(None, "Phần A thiếu Category")

    h1 = next(((n, l) for n, l in body if re.match(r"^# ", l)), None)
    if h1:
        check_do_dai(rep, h1[0], "H1", re.sub(r"^#\s+", "", h1[1]))
    if h1 and kwn not in norm(h1[1]):
        rep.error(h1[0], "H1 không chứa từ khóa chính \"%s\"" % kw)
    if not any(kwn in norm(l) for _, l in body if re.match(r"^## ", l)):
        rep.warn(None, "Không có H2 nào chứa nguyên cụm từ khóa chính")
    after = [l for _, l in body[body.index(h1) + 1:]] if h1 else []
    words = norm(strip_markup(" ".join(l for l in after if not re.match(r"^#", l)))).split()
    if kwn not in " ".join(words[:100]):
        rep.error(None, "Từ khóa chính không có trong 100 chữ đầu bài")


# SEO title va H1 (nguoi dung chot 28/10/2026): 55-65 ky tu, ca blog va danh muc
TIEU_DE = (55, 65)


def check_do_dai(rep, no, ten, text):
    text = text.strip()
    if not TIEU_DE[0] <= len(text) <= TIEU_DE[1]:
        rep.error(no, "%s dài %d ký tự, cần %d-%d: %s" % (ten, len(text), TIEU_DE[0], TIEU_DE[1], text))


# Meta description (nguoi dung chot 28/10/2026, blog va danh muc): 150-155 ky tu, tu khoa chinh o dau,
# khong lap qua 2 lan, co tu goi hanh dong
META_MIN, META_MAX, META_DAU = 150, 155, 30
CTA_META = ("xem", "tham khảo", "tìm hiểu", "nhận", "liên hệ", "gọi", "chọn", "so sánh", "tính", "đọc", "đặt",
            "báo giá", "hỏi", "gửi", "mua")


def check_meta(rep, no, meta, kwn):
    if not META_MIN <= len(meta) <= META_MAX:
        rep.error(no, "Meta description dài %d ký tự, cần %d-%d" % (len(meta), META_MIN, META_MAX))
    m = norm(meta)
    vi_tri = m.find(kwn)
    if vi_tri < 0:
        rep.error(no, "Meta description không chứa nguyên cụm từ khóa chính, từ khóa phải đặt ở phần đầu")
    elif vi_tri > META_DAU:
        rep.error(no, "Từ khóa chính nằm ở ký tự %d của meta description, cần đặt ở phần đầu (trong %d ký tự đầu)"
                  % (vi_tri, META_DAU))
    if m.count(kwn) > 2:
        rep.error(no, "Từ khóa chính lặp %d lần trong meta description, tối đa 2" % m.count(kwn))
    if not any(re.search(r"(?<!\w)%s(?!\w)" % re.escape(w), m) for w in CTA_META):
        rep.warn(no, "Meta description chưa có từ gợi hành động (xem, tham khảo, nhận báo giá, liên hệ...)")


def check_seo_dm(rep, seo, body, kw, kwn):
    """Phan A cua noi dung danh muc: Danh muc/Term ID, SEO title, meta description; khong co slug, excerpt, tag."""
    for name in ("Danh mục", "Term ID", "Link danh mục"):
        if not seo.get(name, (None, ""))[1]:
            rep.error(None, "Phần A thiếu dòng %s (lấy từ nghien_cuu/DM_<slug>/danh_muc.json)" % name)
    no, title = seo.get("SEO title", (None, ""))
    if not title:
        rep.error(None, "Phần A thiếu SEO title")
    else:
        check_do_dai(rep, no, "SEO title", title)
        if kwn not in norm(title):
            rep.error(no, "SEO title không chứa từ khóa chính \"%s\"" % kw)
        if re.search(r"20\d\d", title):
            rep.warn(no, "SEO title danh mục gắn năm sẽ cũ nhanh, chỉ giữ khi người dùng muốn")
    no, meta = seo.get("Meta description", (None, ""))
    if not meta:
        rep.error(None, "Phần A thiếu Meta description")
    else:
        check_meta(rep, no, meta, kwn)
    tren = khoi(body)[0]
    words = norm(strip_markup(" ".join(l for _, l in tren if not re.match(r"^#", l)))).split()
    if kwn not in " ".join(words[:50]):
        rep.error(tren[0][0] if tren else None, "Từ khóa chính không có trong 50 chữ đầu khối trên")
    if not any(kwn in norm(l) for _, l in body if re.match(r"^## ", l)):
        rep.warn(None, "Không có H2 nào ở khối dưới chứa nguyên cụm từ khóa chính")


def khoi(body):
    """Tach phan B thanh (khoi tren, khoi duoi) theo 2 dong danh dau."""
    tren, duoi, cur = [], [], None
    for no, line in body:
        s = line.strip().strip("*")
        if s == KHOI_TREN:
            cur = tren
        elif s == KHOI_DUOI:
            cur = duoi
        elif cur is not None:
            cur.append((no, line))
    return tren, duoi


def check_khoi(rep, body):
    marks = [(no, l.strip().strip("*")) for no, l in body if l.strip().strip("*") in (KHOI_TREN, KHOI_DUOI)]
    if [m for _, m in marks] != [KHOI_TREN, KHOI_DUOI]:
        rep.error(None, "Phần B cần đúng 2 dòng đánh dấu, theo thứ tự: %s rồi %s" % (KHOI_TREN, KHOI_DUOI))
        return
    if any(l.strip() for no, l in body if no < marks[0][0]):
        rep.error(marks[0][0], "Có nội dung trước dòng %s, nội dung ngoài 2 khối sẽ không được ghi lên danh mục" % KHOI_TREN)
    tren, duoi = khoi(body)
    for no, l in tren:
        if re.match(r"^#", l):
            rep.error(no, "Khối trên không dùng heading, chỉ 1-2 đoạn văn ngắn")
    n = len(norm(strip_markup(" ".join(l for _, l in tren if not IMAGE.search(l)))).split())
    if not 80 <= n <= 150:
        rep.error(tren[0][0] if tren else None, "Khối trên có %d từ, cần 80-150 (hiện trên lưới sản phẩm, dài quá đẩy sản phẩm xuống)" % n)
    else:
        rep.info(None, "Khối trên %d từ" % n)
    n2 = len(norm(strip_markup(" ".join(l for _, l in duoi))).split())
    rep.info(None, "Khối dưới %d từ" % n2)


def check_san_pham_dm(rep, article, body):
    """Model nhac trong bai phai dang ban trong chinh danh muc (nghien_cuu/DM_<slug>/san_pham.json)."""
    path = os.path.join(nghien_cuu.thu_muc_bai(article), "san_pham.json")
    try:
        with open(path, encoding="utf-8") as f:
            sp = json.load(f)
    except (OSError, ValueError):
        rep.error(None, "Chưa có danh sách sản phẩm của danh mục. Chạy python tools/danh_muc.py doc <slug> trước khi viết")
        return
    ten = " ".join(s["ten"] for s in sp)
    for no, line in body:
        for code in sorted(set(MODEL.findall(PLACEHOLDER.sub(" ", line)))):
            if code not in ten:
                rep.error(no, "Model %s không có trong danh mục này (%s), chỉ nêu sản phẩm đang bán trong danh mục"
                          % (code, os.path.relpath(path, ROOT)))


def check_faq(rep, body):
    """FAQ 3-5 cau (Knowledge 9.6): dem H3 duoi H2 co "câu hỏi thường gặp" hoac "FAQ"."""
    start, n = None, 0
    for no, line in body:
        if re.match(r"^## ", line):
            if start is not None:
                break
            if re.search(r"câu hỏi thường gặp|\bfaq\b", line.lower()):
                start = no
        elif start is not None and re.match(r"^### ", line):
            n += 1
    if start is None:
        rep.info(None, "Không thấy mục FAQ (H2 \"Câu hỏi thường gặp\"), kiểm tra outline đã chốt có FAQ không")
    elif not 3 <= n <= 5:
        rep.warn(start, "FAQ có %d câu, nên 3-5 câu (ít hơn chỉ khi không đủ câu có giá trị)" % n)


LAP_Y = 0.5        # cau o hai muc H2 khac nhau trung tu 50% cum 3 tu tro len thi canh bao (chot 07/12/2026)


def check_lap_y(rep, body):
    """Y lap giua cac phan (loi bi cham nhieu nhat): so tung cau giua cac muc H2 khac nhau bang cum 3 tu.
    Chi canh bao, agent cham van doc va quyet dinh. Bo bang, anh, placeholder."""
    cau_list, muc = [], 0  # muc 0: sapo va doan tra loi nhanh truoc H2 dau
    for no, line in body:
        s = line.strip()
        if re.match(r"^## ", s):
            muc += 1
            continue
        if not s or s.startswith("#") or s.startswith("|") or IMAGE.search(s):
            continue
        s = re.sub(r"^(- |\* |\d+\. )", "", s)
        for c in cau(PLACEHOLDER.sub(" ", s)):
            w = re.findall(r"\w+", no_accent(c).lower())
            if len(w) >= 8:
                cau_list.append((no, muc, c, {" ".join(w[i:i + 3]) for i in range(len(w) - 2)}))
    trung, da = {}, set()  # gom theo cau goc: {dong goc: (cau, [dong lap])}
    for i in range(len(cau_list)):
        if i in da:
            continue
        for j in range(i + 1, len(cau_list)):
            a, b = cau_list[i], cau_list[j]
            if a[1] == b[1] or not a[3] or not b[3]:
                continue
            if len(a[3] & b[3]) / min(len(a[3]), len(b[3])) >= LAP_Y:
                trung.setdefault(a[0], (short(a[2], 60), []))[1].append(b[0])
                da.add(j)
    nhom = sorted(trung.items())
    for d1, (c, ds) in nhom[:8]:
        rep.warn(d1, "Câu có thể lặp ý ở mục H2 khác, dòng %s: \"%s\". Giữ một chỗ đúng phạm vi, chỗ kia xóa hoặc dẫn ngắn"
                 % (", ".join(str(d) for d in sorted(set(ds))), c))
    if len(nhom) > 8:
        rep.warn(None, "Còn %d câu khác có thể lặp ý" % (len(nhom) - 8))


BANG_Y_TOI_DA = 2  # y chinh nam o qua 2 H2 noi dung (goc + 1 cho dan ngan) thi canh bao (chot 08/12/2026)


def doc_bang_y(notes):
    """Bang y o phan C (Knowledge muc 10, diem 10): bang co cot "Cụm nhận diện".
    Tra ve [(dong, y chinh, [cum], heading giu y)] hoac None neu khong co bang."""
    cot, out = None, []
    for no, line in notes:
        s = line.strip()
        if not s.startswith("|"):
            if cot is not None and out:
                break
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if cot is None:
            ten = [norm(c) for c in cells]
            if "cụm nhận diện" in ten:
                cot = (0, ten.index("cụm nhận diện"),
                       next((i for i, t in enumerate(ten) if "heading" in t), len(cells) - 1))
            continue
        if set("".join(cells)) <= set("-: ") or len(cells) <= max(cot):
            continue
        cum = [norm(strip_markup(x)).strip("\"' ") for x in re.split(r"[;,]", cells[cot[1]])]
        cum = [x for x in cum if len(x) >= 2]
        if cum:
            out.append((no, cells[cot[0]], cum, cells[cot[2]]))
    return out if cot is not None else None


def check_bang_y(rep, body, notes):
    """Y chinh trai qua nhieu H2 (cung y, khac chu, check_lap_y khong bat duoc): dem H2 co cum nhan dien
    trong bang y o phan C. Bo sapo, doan tra loi nhanh, ket bai (cho tom tat duoc nhac y chinh), bang va anh."""
    if DM:
        return
    bang = doc_bang_y(notes)
    if bang is None:
        rep.warn(None, "Phần C chưa có bảng ý (Knowledge mục 10, điểm 10): mỗi ý chính một dòng, cột Ý chính | "
                       "Cụm nhận diện | Heading giữ ý. Script dùng bảng này để đếm ý lặp giữa các H2")
        return
    if not bang:
        rep.warn(None, "Bảng ý ở phần C không có dòng nào có cụm nhận diện")
        return
    muc = muc_h2(body)
    i_faq = [i for i, (_, ten, _) in enumerate(muc) if FAQ_H.search(ten)]
    i_ket = (i_faq[0] - 1) if i_faq and i_faq[-1] == len(muc) - 1 else len(muc) - 1
    van = []  # (dong H2, tieu de, [(no, dong da chuan hoa)])
    for i, (no, ten, lines) in enumerate(muc):
        if i == i_ket:
            continue
        ls = [(n, norm(strip_markup(IMAGE.sub(" ", l)))) for n, l in lines
              if l.strip() and not l.strip().startswith("|")]
        van.append((no, ten, ls))
    for no_y, y, cum, giu in bang:
        gap, mau = [], re.compile("|".join(r"(?<!\w)" + re.escape(c) for c in cum))
        for no, ten, ls in van:
            dong = [n for n, l in ls if mau.search(l)]
            if dong:
                gap.append((ten, dong))
        if len(gap) > BANG_Y_TOI_DA:
            rep.warn(no_y, "Ý \"%s\" (cụm %s) nằm ở %d H2: %s. Giữ ở \"%s\", chỗ khác xóa hoặc dẫn ngắn nửa câu"
                     % (short(y, 50), ", ".join("\"%s\"" % c for c in cum), len(gap),
                        "; ".join("%s (dòng %s)" % (short(t, 35), ", ".join(map(str, d))) for t, d in gap),
                        short(giu, 50)))


def check_quick_answer(rep, body):
    """Doan tra loi nhanh 40-60 tu (Knowledge 8.1): khoi cuoi truoc H2 dau tien (gop voi mo bai neu chi co 1 khoi)."""
    blocks, cur = [], []
    for no, line in body:
        s = line.strip()
        if re.match(r"^## ", s):
            break
        if re.match(r"^# ", s) or not s or IMAGE.fullmatch(s) or PLACEHOLDER.fullmatch(s):
            if cur:
                blocks.append(cur)
            cur = []
            continue
        cur.append((no, s))
    if cur:
        blocks.append(cur)
    if not blocks:
        rep.warn(None, "Không thấy mở bài và đoạn trả lời nhanh trước H2 đầu tiên")
        return
    qa = blocks[-1]
    n = len(norm(strip_markup(" ".join(s for _, s in qa))).split())
    gop = " (gộp với mở bài)" if len(blocks) == 1 else ""
    if not 40 <= n <= 60:
        rep.warn(qa[0][0], "Đoạn trả lời nhanh%s có %d từ, cần 40-60 (Knowledge 8.1)" % (gop, n))
    else:
        rep.info(qa[0][0], "Đoạn trả lời nhanh%s %d từ" % (gop, n))


def check_price_note(rep, body):
    """Gia phai ghi "giá tham khảo" kem thoi diem (file 1 muc 4.2)."""
    price_lines = [no for no, line in body if re.search(r"\d{1,3}(?:\.\d{3})+\s*(đồng|đ\b|vnđ)", line, re.I)]
    text = norm(" ".join(l for _, l in body))
    if price_lines and "tham khảo" not in text:
        rep.warn(price_lines[0], "Bài có giá nhưng không ghi \"giá tham khảo tại thời điểm [ngày]\"")


def check_placeholders(rep, body, notes):
    counts = {}
    for no, line in body:
        for m in PLACEHOLDER.finditer(line):
            counts.setdefault(m.group(1), []).append(no)
    for kind, nos in counts.items():
        if kind == "ẢNH":
            continue
        rep.info(None, "[%s] còn %d chỗ trong phần B, dòng %s" % (kind, len(nos), ", ".join(map(str, nos))))
    if not notes:
        rep.error(None, "Thiếu phần C. Ghi chú cho người duyệt")
    elif any(k in counts for k in ("CẦN BỔ SUNG", "CẦN KIỂM TRA", "CHỜ XÁC NHẬN", "LINK")):
        text = " ".join(l for _, l in notes)
        for kind in ("CẦN BỔ SUNG", "CẦN KIỂM TRA", "CHỜ XÁC NHẬN", "LINK"):
            if kind in counts and kind not in text:
                rep.error(None, "Phần B có [%s] nhưng phần C không liệt kê" % kind)


# ---------- Doi chieu voi file CSV san pham ----------

MODEL = re.compile(r"\b[A-Z]{2,}[A-Z0-9]*-\d+W?\b|\bHB0\dL \d+/\d+W\b")


def load_csv(path):
    models = {}
    with open(path, encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            for code in MODEL.findall(row["name"]):
                models[code] = row
    return models


PRICE = re.compile(r"(\d{1,3}(?:\.\d{3})+)\s*(đồng|đ\b|vnđ)(\s*/\s*(m²|m2|m³|m\b|kwh|tháng|năm|giờ))?", re.I)
# Chung nhan hay bi bia: chi duoc neu khi co trong cot cert/ip cua CSV (file 1 muc 3, quy tac 1)
CERTS = ["UL", "cUL", "DLC", "ENEC", "TÜV", "TUV", "SASO", "ETL", "CB", "GS", "SAA", "PSE", "KC", "BIS",
         "ISO", "CE", "RoHS", "FCC", "ERP", "LM-80", "TM-21"]
# Ma tieu chuan da kiem tra nguon (Knowledge muc 6). Ma khac phai ghi nguon o phan C hoac dat trong [CAN KIEM TRA]
STANDARD = re.compile(r"\b(TCVN|QCVN|IEC|EN|ISO|CIE)\s?\d[\d.\-]*(?:-\d+)?(?::\d{4})?")
TIEU_CHUAN = os.path.join(ROOT, "tieu_chuan_da_kiem.csv")


def load_tieu_chuan():
    """Danh sach tieu chuan da tra nguon chinh thuc (tieu_chuan_da_kiem.csv): ma (bo hau to /BYT, /BXD) -> dong."""
    try:
        rows = list(csv.DictReader(open(TIEU_CHUAN, encoding="utf-8-sig")))
    except OSError:
        return {}
    return {re.sub(r"/\w+$", "", r["ma"].strip()): r for r in rows if r.get("ma")}


def check_standard(rep, no, code, verified, notes_text):
    base = code.split(":")[0]
    row = verified.get(code)
    if row:
        if row.get("tinh_trang", "").startswith("đã thay thế"):
            rep.warn(no, "%s đã bị thay thế bởi %s (tieu_chuan_da_kiem.csv), dùng bản mới" % (code, row.get("thay_the_boi")))
        return
    cung_so = [k for k in verified if k.split(":")[0] == base]
    if cung_so and ":" not in code:
        return  # viet ma khong kem nam, vi du "IEC 60529"
    if cung_so:
        rep.warn(no, "%s: năm ban hành khác danh sách đã kiểm tra (%s)" % (code, ", ".join(cung_so)))
        return
    if code not in notes_text and base not in notes_text:
        rep.warn(no, "Mã tiêu chuẩn %s chưa có trong tieu_chuan_da_kiem.csv và phần C không ghi nguồn. "
                     "Tra nguồn chính thức rồi thêm vào danh sách, hoặc để [CẦN KIỂM TRA]" % code)


def nums(pattern, text):
    return [to_int(x) for x in re.findall(pattern, text)]


def check_against_csv(rep, body, models, csv_name, notes_text=""):
    prices = {to_int(r["price"]) for r in models.values() if r["price"].strip("0 ")}
    verified = load_tieu_chuan()
    certs_csv = set()
    for r in models.values():
        for tok in re.split(r"[,.;\s]+", "%s %s" % (r.get("cert", ""), r.get("ip", ""))):
            if tok:
                certs_csv.add(tok.lower())
    for no, line in body:
        text = PLACEHOLDER.sub(" ", line)
        if re.match(r"^#{1,4} ", line):
            heading = True
        else:
            heading = False
        line_prices = []
        for m in PRICE.finditer(text):
            if m.group(3):
                continue  # don gia xay dung, gia dien... khong phai gia den
            if text[:m.start()].rstrip().endswith("="):
                continue  # ket qua phep tinh (tien dien, tong tien den), khong phai gia niem yet
            line_prices.append(to_int(m.group(1)))
            if to_int(m.group(1)) not in prices:
                rep.warn(no, "Giá %s không khớp sản phẩm nào trong %s" % (m.group(0), csv_name))

        # Chung nhan khong co trong du lieu san pham
        for c in CERTS:
            if re.search(r"(?<![\w-])%s(?![\w-])" % re.escape(c), text) and c.lower() not in certs_csv:
                ma = [models.get(x) for x in MODEL.findall(text) if models.get(x)]
                if re.search(r"philips|rạng đông|điện quang|signify", text, re.I) and \
                        not any(re.search(r"cao cấp|haledco", r.get("brand", ""), re.I) for r in ma):
                    rep.warn(no, "Chứng nhận \"%s\" của hãng khác: chỉ giữ khi hãng công bố, ghi nguồn ở phần C" % c)
                    continue
                rep.error(no, "Chứng nhận \"%s\" không có trong %s. Chỉ nêu chứng nhận trang sản phẩm công bố, "
                              "chưa có nguồn thì để [CẦN KIỂM TRA]" % (c, csv_name))
        # Ma tieu chuan chua co nguon
        for m in STANDARD.finditer(text):
            check_standard(rep, no, re.sub(r"\s+", " ", m.group(0)), verified, notes_text)
        # Ten du an, khach hang (Knowledge muc 1: chi dung khi nguoi dung cung cap)
        if re.search(r"(dự án|công trình|nhà máy|khách hàng|tập đoàn|công ty)\s+(của\s+)?[A-ZĐ][\wÀ-ỹ]*\s+[A-ZĐ]", text) \
                or re.search(r"\bđã (lắp|cung cấp|thi công|lắp đặt)( đặt)? (cho|tại)\b", text, re.I):
            rep.warn(no, "Nêu dự án, khách hàng cụ thể: chỉ dùng khi người dùng đã cung cấp (Knowledge mục 1)")

        codes = sorted(set(MODEL.findall(text)))
        if not codes:
            continue
        known = {}
        for code in codes:
            if code in models:
                known[code] = models[code]
            else:
                rep.warn(no, "Model %s không có trong %s, kiểm tra lại tên model" % (code, csv_name))
        if not known:
            continue
        names = ", ".join(known)
        # Hang khac (Philips, Rang Dong, Dien Quang): thong so duoc lay theo hang cong bo, gia ghi khoang gia thi truong
        # (nguoi dung chot 26/10/2026), nen lech CSV chi canh bao, nguon ghi o phan C
        hang_khac = all(not re.search(r"cao cấp|haledco", r.get("brand", ""), re.I) for r in known.values())
        # Mot dong co the co nhieu gia tri va nhieu model: bao loi khi khong gia tri nao khop model nao trong dong
        # CSV co the ghi muc "tren X" (">0.95", ">70") hoac khoang ("50000-65000"), bang HLB tu 12/12/2026
        def khop(x, v):
            if isinstance(v, str) and (v.startswith(">") or "-" in v):
                try:
                    x = float(str(x).replace(",", "."))
                    if v.startswith(">"):
                        return x >= float(v[1:])
                    lo, hi = (float(p) for p in v.split("-", 1))
                    return lo <= x <= hi
                except ValueError:
                    return False
            return x == v

        def cmp(label, found, values, error=True, fmt=str):
            values = {v for v in values if v not in (None, "")}
            if found and values and not any(khop(x, v) for x in found for v in values):
                msg = "%s: %s trong bài %s, CSV ghi %s" % (names, label, ", ".join(fmt(x) for x in found),
                                                           ", ".join(sorted(fmt(v) for v in values)))
                if hang_khac and error:
                    rep.warn(no, msg + ". Hãng khác: dùng được số hãng công bố hoặc khoảng giá thị trường, ghi nguồn ở phần C")
                else:
                    (rep.error if error else rep.warn)(no, msg)

        cmp("quang thông (lm)", nums(r"(\d{1,3}(?:\.\d{3})+|\d{4,})\s*lm\b", text),
            {to_int(x) for r in known.values() for x in r["lm"].split("/") if x.strip()})  # CSV co the ghi nhieu muc "16500/16500/15750"
        cmp("PF", [x.replace(",", ".") for x in re.findall(r"PF\D{0,10}(\d[,.]\d+)", text)],
            {r["pf"] for r in known.values()})
        cmp("Ra", re.findall(r"\bRa\D{0,10}(\d{2})\b", text), {r["ra"] for r in known.values()})
        cmp("cấp bảo vệ", re.findall(r"\bIP\s?(\d{2})\b", text),
            {x for r in known.values() for x in re.findall(r"IP(\d{2})", r["ip"])}, fmt=lambda x: "IP" + x)
        if line_prices:
            listed = {to_int(r["price"]) for r in known.values() if r["price"].strip("0 ")}
            if not listed and not hang_khac:
                rep.error(no, "%s: trang sản phẩm ghi giá Liên hệ (CSV giá 0), bài không được nêu giá" % names)
            elif not listed:
                rep.warn(no, "%s: website ghi giá Liên hệ, giá trong bài phải là khoảng giá thị trường có nguồn ở phần C" % names)
            else:
                cmp("giá (đồng)", line_prices, listed, fmt=lambda x: "{:,}".format(x).replace(",", "."))
        # Cong suat, tuoi tho: dong co the nhac den den cu (cao ap 250W, 10.000 gio) nen chi canh bao
        no_codes = MODEL.sub(" ", text)
        cmp("công suất (W)", [int(x) for x in re.findall(r"(?<![\d.,/])(\d{2,3})\s?W\b(?!/)", no_codes)],
            {to_int(r["w"]) for r in known.values() if r["w"].strip()}, error=False)
        cmp("tuổi thọ (giờ)", [x for x in nums(r"(\d{1,3}(?:\.\d{3})+|\d{5,})\s*giờ", text) if x >= 10000],
            {r["life"].strip() if "-" in r["life"] else to_int(r["life"]) for r in known.values() if r["life"].strip()},
            error=False)
        eff = [float(x.replace(",", ".")) for x in re.findall(r"(\d{2,3}(?:,\d+)?)\s*lm/W", text)]
        calc = [to_int(x) / to_int(r["w"]) for r in known.values() if r["w"].strip()
                for x in r["lm"].split("/") if x.strip()]
        if eff and calc and not any(abs(e - c) <= 1 for e in eff for c in calc):
            rep.warn(no, "%s: hiệu suất trong bài %s lm/W, tính từ CSV %s lm/W" % (
                names, ", ".join("%g" % e for e in eff), ", ".join("%.0f" % c for c in calc)))


def check_outline(rep, article, body):
    """Heading bai phai dung outline da chot (viet.md buoc 3), luu o nghien_cuu/<bai>/outline.md."""
    outline = nghien_cuu.doc_outline(article)
    if outline is None:
        rep.info(None, "Chưa lưu outline đã chốt (tools/nghien_cuu.py luu-outline), chưa so heading với outline")
        return
    heads = [(no, len(m.group(1)), m.group(2)) for no, l in body for m in [re.match(r"^(#{1,4}) (.+?)\s*$", l)] if m]
    for level, j, msg in nghien_cuu.so_outline([(l, t) for _, l, t in heads], outline):
        rep.add(level, heads[j][0] if j is not None else None, msg)


def check_chep_bai(rep, article, body):
    """Doan trung dai voi bai top SERP da luu (nghien_cuu/<bai>/serp/)."""
    nguon = nghien_cuu.doc_serp(article)
    if not nguon:
        rep.info(None, "Chưa lưu văn bản bài top SERP (tools/nghien_cuu.py luu-serp), chưa kiểm tra chép bài")
        return
    lines = [(no, strip_markup(l)) for no, l in body if not IMAGE.search(l)]
    for no, n, doan, url in nghien_cuu.doan_trung(lines, nguon):
        msg = "%d từ liền nhau trùng bài %s: \"%s\". Viết lại bằng ý và lời của mình" % (n, url, short(doan, 90))
        (rep.error if n >= nghien_cuu.N_LOI else rep.warn)(no, msg)
    rep.info(None, "Đã so với %d bài top SERP" % len(nguon))


# ---------- File quy tac cham rut gon ----------

def ma_nguon(dm=False):
    out = []
    for name in (NGUON_QUY_TAC_DM if dm else NGUON_QUY_TAC):
        with open(os.path.join(ROOT, name), "rb") as f:
            out.append("%s %s" % (name, hashlib.sha256(f.read()).hexdigest()[:12]))
    return out


def check_quy_tac(rep):
    """cham_chung.md phai duoc lam tu dung ban file 1, viet_blog, Knowledge hien tai (dong 'Ma nguon:')."""
    path = QUY_TAC_DM if DM else QUY_TAC
    if not os.path.isfile(path):
        return
    with open(path, encoding="utf-8") as f:
        text = f.read()
    m = re.search(r"^Mã nguồn: (.*)$", text, re.M)
    if not m or m.group(1).strip() != "; ".join(ma_nguon(DM)):
        rep.warn(None, "%s làm từ bản quy tắc/Knowledge cũ. Agent đánh giá đọc file gốc cho lần chấm này; "
                       "cập nhật file rồi chạy --cap-nhat-quy-tac%s" % (os.path.basename(path), " --danh-muc" if DM else ""))


def cap_nhat_quy_tac(dm=False):
    path = QUY_TAC_DM if dm else QUY_TAC
    with open(path, encoding="utf-8") as f:
        text = f.read()
    line = "Mã nguồn: " + "; ".join(ma_nguon(dm))
    text, n = re.subn(r"^Mã nguồn: .*$", line, text, flags=re.M)
    if not n:
        sys.exit("%s thiếu dòng 'Mã nguồn: ...'" % os.path.basename(path))
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print("Đã ghi: " + line)


def tim_csv(base):
    # sap theo ngay trong ten file (dd-mm-yyyy), sap theo chu thi 01-11 dung truoc 21-10
    found = sorted(glob.glob(os.path.join(base, "du_lieu_san_pham_*.csv")), key=lambda f: re.findall(r"(\d{2})-(\d{2})-(\d{4})", f)[-1][::-1] if re.findall(r"(\d{2})-(\d{2})-(\d{4})", f) else ())
    return found[-1] if found else None


def tra(value, csv_path):
    """Tim trong CSV theo ma model (mot phan ten) hoac so (quang thong, gia, cong suat). In cac dong khop va so dong."""
    rows = list(csv.DictReader(open(csv_path, encoding="utf-8-sig")))
    q = value.strip()
    digits = re.sub(r"[.,\s]", "", q)
    hits = []
    for r in rows:
        if digits.isdigit():
            vals = [re.sub(r"[.,\s]", "", r.get(k) or "") for k in ("lm", "price", "regular_price")]
            if digits in vals or re.fullmatch(digits + r"W?", re.sub(r"\s", "", r.get("w") or "")):
                hits.append(r)
        elif q.lower() in r["name"].lower():
            hits.append(r)
    keys = [k for k in ("name", "w", "lm", "pf", "ra", "ip", "goc", "price", "url") if k in (rows[0] if rows else {})]
    print("Tra \"%s\" trong %s: %d dòng khớp" % (q, os.path.basename(csv_path), len(hits)))
    for r in hits:
        print("- " + " | ".join("%s=%s" % (k, r.get(k, "")) for k in keys))


def ghi_da_kiem(article, n_err):
    """Ghi lai lan chay tren noi dung nay, de phieu_duyet.py ghi biet da kiem tra co hoc dung ban dang cham."""
    try:
        with open(DA_KIEM, encoding="utf-8") as f:
            state = json.load(f)
    except (OSError, ValueError):
        state = {}
    with open(article, "rb") as f:
        sha = hashlib.sha256(f.read()).hexdigest()
    state[os.path.basename(article)] = {"sha256": sha, "loi": n_err,
                                        "luc": datetime.datetime.now().isoformat(timespec="seconds")}
    os.makedirs(os.path.dirname(DA_KIEM), exist_ok=True)
    with open(DA_KIEM, "w", encoding="utf-8", newline="\n") as f:
        json.dump(state, f, ensure_ascii=False, indent=1)


# ---------- Chay ----------

def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(allow_abbrev=False)
    ap.add_argument("article", nargs="?")
    ap.add_argument("--csv", help="file CSV san pham (mac dinh: file du_lieu_san_pham_*.csv moi nhat)")
    ap.add_argument("--gon", action="store_true", help="chi in LOI, CANH BAO va dong tom tat")
    ap.add_argument("--tra", help="tra CSV theo ma model hoac so")
    ap.add_argument("--cap-nhat-quy-tac", action="store_true")
    ap.add_argument("--danh-muc", action="store_true", help="voi --cap-nhat-quy-tac: cap nhat cham_danh_muc.md")
    ap.add_argument("--khong-mang", action="store_true", help="khong mo link de kiem tra (khi khong co mang)")
    args = ap.parse_args()
    if args.cap_nhat_quy_tac:
        return cap_nhat_quy_tac(args.danh_muc)
    if args.tra:
        csv_path = args.csv or tim_csv(ROOT)
        if not csv_path:
            sys.exit("Không thấy file CSV sản phẩm")
        return tra(args.tra, csv_path)
    if not args.article:
        ap.error("cần file bài")
    args.article = duong_dan.tim_bai(args.article)
    global MANG
    MANG = not args.khong_mang

    sections = parse(args.article)
    missing = [k for k in "AB" if k not in sections]
    if missing:
        print("File sai cấu trúc: thiếu phần %s (tiêu đề dạng \"# A.\", \"# B.\", \"# C.\")" % ", ".join(missing))
        sys.exit(2)
    a, b, c = sections["A"], sections["B"], sections.get("C", [])
    global DM, LINK_DM
    DM = os.path.basename(args.article).startswith("DM_")

    global LOAI_BO
    LOAI_BO = doc_loai_bo(args.article)
    rep = Report()
    with open(args.article, encoding="utf-8") as f:
        goc = f.read()
    if unicodedata.normalize("NFC", goc) != goc:
        dong = next(i for i, l in enumerate(goc.splitlines(), 1) if unicodedata.normalize("NFC", l) != l)
        rep.error(dong, "File có chữ tiếng Việt dạng tổ hợp (NFD), từ dòng này. Chuẩn hóa cả file về NFC "
                        "(python -c \"import unicodedata,sys;p=sys.argv[1];t=open(p,encoding='utf-8').read();"
                        "open(p,'w',encoding='utf-8',newline='\\n').write(unicodedata.normalize('NFC',t))\" <file>)")
    seo = seo_fields(a)
    if DM:
        LINK_DM = seo.get("Link danh mục", (None, ""))[1].strip("` ")
        check_khoi(rep, b)
        check_san_pham_dm(rep, args.article, b)
    check_text(rep, a + b)
    check_connectors(rep, b)
    check_numbers(rep, b)
    check_structure(rep, b)
    check_links(rep, b)
    check_images(rep, b, (seo.get("Slug", (None, ""))[1] or " ").split(" ")[0])
    check_seo(rep, seo, b)
    check_trinh_bay(rep, b, seo.get("Focus keyword", (None, ""))[1])
    check_faq(rep, b)
    check_lap_y(rep, b)
    check_bang_y(rep, b, c)
    if not DM:
        check_quick_answer(rep, b)
    check_price_note(rep, b)
    check_placeholders(rep, b, c)
    check_outline(rep, args.article, b)
    check_chep_bai(rep, args.article, b)
    check_quy_tac(rep)

    csv_path = args.csv or tim_csv(ROOT)
    if csv_path:
        check_against_csv(rep, b, load_csv(csv_path), os.path.basename(csv_path), " ".join(l for _, l in c))
    else:
        rep.info(None, "Không tìm thấy file CSV sản phẩm, bỏ qua đối chiếu thông số và giá")

    n_err, n_warn = len(rep.items["LỖI"]), len(rep.items["CẢNH BÁO"])
    ghi_da_kiem(args.article, n_err)
    print("KIỂM TRA CƠ HỌC: %s" % args.article)
    for level, items in rep.items.items():
        if args.gon and level == "THÔNG TIN":
            print("\n" + "Thông tin: " + "; ".join(m for _, m in items))
            continue
        if args.gon and not items:
            continue
        print("\n## %s (%d)" % (level, len(items)))
        for line, msg in sorted(items, key=lambda x: x[0] or 0):
            print("- %s%s" % ("[dòng %d] " % line if line else "", msg))
    print("\nTổng: %d lỗi, %d cảnh báo. %s" % (
        n_err, n_warn, "Sửa hết LỖI trước khi đăng bản nháp." if n_err else "Không có lỗi cơ học."))
    sys.exit(1 if n_err else 0)


if __name__ == "__main__":
    main()

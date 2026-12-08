"""Quan ly anh cho bai viet: doc cac cho [ANH: ...] trong bai kem ngu canh doan van, tai anh san pham that,
chuan hoa anh, ghi danh sach anh de wp_draft.py chen vao ban nhap.

Cach dung:
  python tools/tao_anh.py liet-ke <file_bai.md>                  # cac cho [ANH], ngu canh, trang thai
  python tools/tao_anh.py phan-loai <file_bai.md>                # goi y nguon cho tung cho [ANH], doi chieu CSV san pham
  python tools/tao_anh.py san-pham <slug>                        # anh that cua san pham tren website
  python tools/tao_anh.py anh-bai-cu <file_bai.md | ID bai>      # anh dang co trong bai cu tren website (bai viet lai)
  python tools/tao_anh.py tai <url> <file_ra>                    # tai mot anh ve may
  python tools/tao_anh.py chuan-hoa <file_vao> <file_ra.jpg> [--cat] [--vung x,y,rong,cao]
                                                                 # --vung: cat vung (px tren anh goc) truoc khi doi ve 820 px
  python tools/tao_anh.py ghi <file_bai.md> --ten <ten file trong [ANH]> --file <anh.jpg> --nguon python|canva|website|nguoi-dung|video|nha-san-xuat
                         [--kieu so-do|ghep-anh-that]                 # bat buoc voi anh python
                         --alt "..." --chu-thich "..." --khop-ngu-canh "<doan van can gi, anh cho thay gi>" [--mo-ta-media "..."]
                         [--url-website URL] [--media-id ID] [--dai-dien] [--ghi-chu "..."] [--prompt "..."] [--tac-gia "..."]
                                                                 # alt, chu thich, mo ta Media do agent viet theo noi dung anh that
                                                                 # va ngu canh doan van (nguoi dung chot 01/12/2026)
                         [--url-nguon <link video co moc thoi gian> --kenh "<ten kenh>" --nen youtube|tiktok|facebook|instagram]
                                                                 # anh canva bat buoc --prompt (prompt da dung)
                                                                 # anh video bat buoc --url-nguon, --kenh, --nen (tools/anh_video.py)
  python tools/tao_anh.py thu-vien "<tu khoa tieng Viet>"           # anh da duyet, da tai len o bai khac, dung lai duoc
  python tools/tao_anh.py dung-lai <file_bai.md> --ten <ten> --tu <bai>--<ten file> --alt "..." --chu-thich "..." --khop-ngu-canh "..." [--dai-dien]
                                                                 # dung lai media co san, khong tai lai
  python tools/tao_anh.py kiem <file_bai.md> [--khong-web]       # du anh, dung chuan, alt hop le, ten anh khong trung slug
  python tools/tao_anh.py duyet <file_bai.md> --ten <ten file> --trang-thai duyet|lam_lai|loai_bo|cho_duyet [--ghi-chu "..."]
                                                                 # chep quyet dinh tu trang Duyet anh HLB vao anh.json

wp_draft.py chi chen anh co trang_thai "duyet"; anh chua duyet duoc xu ly nhu anh thieu.
Anh "loai_bo" (nguoi dung bam Loai bo anh tren bang, chot 25/11/2026): giu dong [ANH] trong bai (phieu duyet con hieu luc),
wp_draft.py bo han cho anh do va chu thich khi dang nhap, kiem tinh la da xu ly, liet-ke/phan-loai bo qua, khong tao anh thay the.

Chuan anh tao ra (nguoi dung chot 21/10/2026): JPG, rong 800-850 px (mac dinh 820), cao 400-800 px,
toi da 200 KB (chot 16/11/2026), ten file dung nhu goi y trong [ANH].
Ten anh (bo .jpg) khong duoc trung slug cua bai dang viet, cung khong trung slug bai, trang, san pham, danh muc
hay anh da co tren website. WordPress tao trang dinh kem (attachment) theo ten file; trung slug thi link bai
co the bi chuyen huong sang trang anh hoac file anh. Anh nguon website dung lai URL co san tren website, khong ap chuan nay.
Anh luu o anh/<ten bai>/, danh sach o anh/<ten bai>/anh.json. File bai .md khong bi sua,
nen phieu duyet khong mat hieu luc khi them anh. Script nay khong tai gi len website.
"""
import argparse
import glob
import json
import os
import re
import sys
import urllib.parse
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import duong_dan  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://denlednhaxuongcaocap.com"
IMAGE = re.compile(r"\[ẢNH:([^\]]*)\]")
NGUON = ("python", "canva", "website", "nguoi-dung", "video", "nha-san-xuat")
# Anh san pham tu trang chinh hang (nguoi dung chot 01/12/2026): duoc lay, cat ghep bo het logo, watermark, so dien thoai,
# website cua ben trung gian (nha phan phoi, dai ly, cua hang). Logo chinh hang tren than den giu duoc. Bat buoc --url-nguon, --tac-gia (ten hang).
# Python chi cho so do, bang, bieu do, nhan thong so (KIEU "so-do") hoac ghep tu anh that (KIEU "ghep-anh-that":
# luoi_san_pham, san_pham_va_khong_gian). Khong ve Python thay anh san pham hay canh that (nguoi dung chot 01/12/2026).
KIEU_PYTHON = ("so-do", "ghep-anh-that")
# Cho anh noi ve san pham: goi y nguon nha-san-xuat khi website HLB khong co model
SAN_PHAM = re.compile(r"model|mẫu đèn|HALEDCO|Rạng Đông|Philips|Điện Quang|Paragon|bóng|bộ đèn|máng đèn|đèn tròn|đèn thẳng|chụp|đầu cáp", re.I)
CHO_SO_DO = re.compile(r"sơ đồ|bảng|biểu đồ|cách đọc|so sánh|các bước|quy trình|mặt cắt|góc chiếu|thông số|công thức|"
                       r"lux|infographic|nhãn|ký hiệu|tính toán|bố trí", re.I)
# Nguoi dung chot 30/11/2026: bo han lay anh kho (Unsplash, Pixabay, Pexels). Nguon "kho-anh" chi con o anh.json cu,
# kiem va wp_draft.py van doc duoc; khong ghi anh kho moi, khong dung lai anh kho qua thu-vien.
# Anh cat tu video (tools/anh_video.py, chot 30/11/2026): chu thich ghi nguon anh (kenh, nen tang, link video)
NEN = {"youtube": "YouTube", "tiktok": "TikTok", "facebook": "Facebook", "instagram": "Instagram"}
RONG, MIN_RONG, MAX_RONG = 820, 800, 850
MIN_CAO, MAX_CAO = 400, 800
MAX_KB = 200  # nguoi dung chot 16/11/2026
GACH = re.compile("[\u2013\u2014]")
MAX_ALT = 125
# Goi y nguon theo mo ta, thu tu uu tien tu tren xuong
GOI_Y = (("nguoi-dung", re.compile(r"công trình|dự án|thực tế|khách hàng|lắp đặt tại|đội thi công", re.I)),
         ("python", re.compile(r"sơ đồ|bảng|biểu đồ|cách đọc|minh họa (ý nghĩa|cách)|so sánh|các bước|quy trình|mặt cắt|"
                               r"góc chiếu|thông số|công thức|lux|infographic|nhãn|ký hiệu", re.I)),
         # Anh khong gian chung: thu vien da duyet, roi khung video (anh_video.py, chot 30/11/2026), Canva sau cung
         ("thu-vien, video", re.compile(r"toàn cảnh|không gian|nhà xưởng|nhà kho|kho hàng|xưởng|nhà máy", re.I)))


TEN_HOP_LE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*\.jpg$")
# Cac loai noi dung tren website co slug co the dung voi trang dinh kem cua anh
LOAI_SLUG = (("bài viết", "wp/v2/posts"), ("trang", "wp/v2/pages"), ("sản phẩm", "wp/v2/product"),
             ("ảnh", "wp/v2/media"), ("chuyên mục", "wp/v2/categories"), ("danh mục sản phẩm", "wp/v2/product_cat"))


def thu_muc(article):
    return os.path.join(ROOT, "anh", os.path.splitext(os.path.basename(article))[0])


def manifest_path(article):
    return os.path.join(thu_muc(article), "anh.json")


def doc_cho_anh(article):
    """Cac cho [ANH: noi dung | alt: ... | ten file: ...] trong phan B, theo thu tu, kem ngu canh:
    heading gan nhat va doan van ngay truoc, ngay sau cho anh."""
    with open(article, encoding="utf-8") as f:
        lines = f.read().splitlines()
    start = next((i for i, l in enumerate(lines) if l.startswith("# B.")), 0)
    end = next((i for i, l in enumerate(lines) if l.startswith("# C.")), len(lines))
    out, heading = [], ""

    def doan(rng):
        for j in rng:
            s = lines[j].strip()
            if s and not s.startswith(("#", "[", "|", "---")):
                return IMAGE.sub("", s)
        return ""

    for i in range(start, end):
        line = lines[i]
        if re.match(r"^#{1,4} ", line) and not line.startswith("# B."):
            heading = line.lstrip("#").strip()
        for m in IMAGE.finditer(line):
            parts = [p.strip() for p in m.group(1).split("|")]
            item = {"mo_ta": parts[0], "alt": "", "ten": "", "heading": heading,
                    "doan_truoc": doan(range(i - 1, start, -1)), "doan_sau": doan(range(i + 1, end))}
            for p in parts[1:]:
                k, _, v = p.partition(":")
                if k.strip().lower() == "alt":
                    item["alt"] = v.strip()
                elif k.strip().lower() == "tên file":
                    item["ten"] = v.strip()
            out.append(item)
    return out


def slug_bai(article):
    """Slug cua bai, lay o dong '| Slug | ... |' trong phan A."""
    with open(article, encoding="utf-8") as f:
        for line in f:
            m = re.match(r"^\|\s*Slug\s*\|\s*([^|(]+)", line, re.I)
            if m:
                return m.group(1).strip().strip("`/").split("/")[-1]
            # File danh muc (DM_*.md) khong co dong Slug: lay slug tu dong '| Link danh muc | ... |'
            m = re.match(r"^\|\s*Link danh mục\s*\|\s*(\S+)", line, re.I)
            if m and m.group(1).startswith("http"):
                return m.group(1).strip().strip("`").rstrip("/").split("/")[-1]
    return ""


def bo_hau_to(slug):
    """WordPress them -2, -3 khi trung; so sanh ca ban da bo hau to so."""
    return re.sub(r"-\d+$", "", slug)


def tra_slug(goc, loai):
    """Noi dung loai (nhan, duong dan REST) co slug dung bang goc. None khi khong kiem tra duoc."""
    nhan, duong = loai
    try:
        data = json.loads(get("%s/wp-json/%s?slug=%s&_fields=id,slug,link" % (SITE, duong, urllib.parse.quote(goc)),
                              timeout=20))
    except Exception:
        return None
    return ["%s %s (ID %s)" % (nhan, d.get("link", ""), d.get("id")) for d in data if isinstance(d, dict)]


def slug_trung_website(ds_goc):
    """{goc: (danh sach trung, danh sach loai khong kiem tra duoc)} cho nhieu ten anh.
    Goi song song 4 luong (lan luot mat hon 2 phut cho 10 anh; nhieu luong hon thi website tu choi)."""
    from concurrent.futures import ThreadPoolExecutor
    cap = [(g, l) for g in ds_goc for l in LOAI_SLUG]
    with ThreadPoolExecutor(4) as ex:
        kq = list(ex.map(lambda x: tra_slug(*x), cap))
    out = {g: ([], []) for g in ds_goc}
    for (g, (nhan, _)), r in zip(cap, kq):
        if r is None:
            out[g][1].append(nhan)
        else:
            out[g][0].extend(r)
    return out


def doc_csv():
    """(ten san pham, url, ma model) tu file du_lieu_san_pham_*.csv moi nhat."""
    import csv
    import glob
    # sap theo ngay trong ten file (dd-mm-yyyy), sap theo chu thi 01-11 dung truoc 21-10
    found = sorted(glob.glob(os.path.join(ROOT, "du_lieu_san_pham_*.csv")), key=lambda f: re.findall(r"(\d{2})-(\d{2})-(\d{4})", f)[-1][::-1] if re.findall(r"(\d{2})-(\d{2})-(\d{4})", f) else ())
    if not found:
        return []
    with open(found[-1], encoding="utf-8-sig") as f:
        out = []
        for r in csv.DictReader(f):
            ma = r["name"].split()[-1] if r.get("name") else ""
            out.append((r.get("name", ""), r.get("url", ""), ma))
        return out


def doc_manifest(article):
    try:
        with open(manifest_path(article), encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return {"bai": os.path.basename(article), "anh": []}


def get(url, timeout=60):
    req = urllib.request.Request(url, headers={"User-Agent": "HLB-anh/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def loi_chuan(path):
    """Danh sach loi so voi chuan anh tao ra."""
    from PIL import Image
    loi = []
    if not path.lower().endswith(".jpg"):
        loi.append("phải là file .jpg")
    with Image.open(path) as im:
        if im.format != "JPEG":
            loi.append("định dạng thật là %s, cần JPEG" % im.format)
        if not MIN_RONG <= im.width <= MAX_RONG:
            loi.append("rộng %d px, cần %d-%d px" % (im.width, MIN_RONG, MAX_RONG))
        if not MIN_CAO <= im.height <= MAX_CAO:
            loi.append("cao %d px, cần %d-%d px" % (im.height, MIN_CAO, MAX_CAO))
    if os.path.getsize(path) // 1024 > MAX_KB:
        loi.append("nặng %d KB, tối đa %d KB" % (os.path.getsize(path) // 1024, MAX_KB))
    return loi


# ---------- Lenh ----------

def da_loai_bo(article):
    """Ten file cac anh nguoi dung da loai bo tren bang (trang_thai loai_bo)."""
    return {a["ten"] for a in doc_manifest(article)["anh"] if a.get("trang_thai") == "loai_bo"}


def cho_can_anh(article):
    """Cac cho [ANH] con can anh: bo cho nguoi dung da loai bo."""
    bo = da_loai_bo(article)
    return [c for c in doc_cho_anh(article) if c["ten"] not in bo]


def liet_ke(args):
    m = {a["ten"]: a for a in doc_manifest(args.article)["anh"]}
    bo = da_loai_bo(args.article)
    if bo:
        print("Bỏ qua %d chỗ ảnh người dùng đã loại bỏ, không tạo ảnh thay thế: %s\n" % (len(bo), ", ".join(sorted(bo))))
    for i, c in enumerate(cho_can_anh(args.article), 1):
        a = m.get(c["ten"])
        status = "CHƯA CÓ" if not a else "%s (%s)" % (a["file"], a["nguon"])
        print("%d. %s\n   alt: %s\n   tên file: %s\n   thuộc mục: %s\n   đoạn trước: %s\n   đoạn sau: %s\n   trạng thái: %s"
              % (i, c["mo_ta"], c["alt"], c["ten"], c["heading"], c["doan_truoc"], c["doan_sau"], status))


def phan_loai(args):
    sp = [x for x in doc_csv() if re.search(r"\d", x[2])]  # chi ma model co so, vd BUFO4-150
    for i, c in enumerate(cho_can_anh(args.article), 1):
        chu = " ".join((c["mo_ta"], c["alt"]))
        khop = [x for x in sp if re.search(r"(?<![\w-])%s(?![\w-])" % re.escape(x[2]), chu, re.I)]
        if khop:
            nguon, ly_do = "website", "có model %s trong CSV" % ", ".join(sorted({x[2] for x in khop}))
        elif SAN_PHAM.search(chu) and not GOI_Y[1][1].search(chu):
            nguon, ly_do = "nha-san-xuat", "nói về sản phẩm, website HLB không có: lấy ảnh trang hãng, cắt bỏ logo bên trung gian"
        else:
            nguon, ly_do = "thu-vien, video", "không khớp mẫu nào, mặc định ảnh không gian chung"
            for n, mau in GOI_Y:
                m = mau.search(chu)
                if m:
                    nguon, ly_do = n, "mô tả có \"%s\"" % m.group(0)
                    break
        print("%d. %s\n   gợi ý nguồn: %s (%s)" % (i, c["ten"], nguon, ly_do))
        for ten, url, _ in khop[:3]:
            slug = url.rstrip("/").split("/")[-1]
            print("   sản phẩm: %s, lấy ảnh: python tools/tao_anh.py san-pham %s" % (ten, slug))
        if nguon == "nguoi-dung":
            print("   chưa có ảnh của người dùng thì làm ảnh theo thứ tự nguồn, Canva sau cùng")
    print("\nĐây chỉ là gợi ý theo từ khóa. Đọc ngữ cảnh đoạn văn (lệnh liet-ke) trước khi chốt nguồn.")


def san_pham(args):
    data = json.loads(get(SITE + "/wp-json/wc/store/v1/products?slug=" + urllib.parse.quote(args.slug)))
    if not data:
        sys.exit("Không thấy sản phẩm slug %s" % args.slug)
    seen = set()
    print("Sản phẩm:", data[0]["name"])
    for img in data[0].get("images", []):
        if img["src"] in seen:
            continue
        seen.add(img["src"])
        print("- media %s: %s\n  alt trên website: %s" % (img.get("id"), img["src"], img.get("alt")))


def anh_bai_cu(args):
    """Anh dang co trong bai cu tren website, kem heading gan nhat, de dung lai cho bai viet lai (nguon website)."""
    import html as h
    if args.bai.isdigit():
        data = [json.loads(get("%s/wp-json/wp/v2/posts/%s?_fields=id,link,content,featured_media" % (SITE, args.bai)))]
    else:
        slug = slug_bai(args.bai) if args.bai.endswith(".md") else args.bai
        if not slug:
            sys.exit("Không đọc được slug bài ở phần A")
        data = json.loads(get("%s/wp-json/wp/v2/posts?slug=%s&_fields=id,link,content,featured_media"
                              % (SITE, urllib.parse.quote(slug))))
        if not data:
            sys.exit("Website chưa có bài slug %s (bài mới, không có ảnh cũ)" % slug)
    bai = data[0]
    noi_dung = bai["content"]["rendered"]
    print("Bài cũ ID %s: %s (ảnh đại diện: media %s)" % (bai["id"], bai["link"], bai.get("featured_media")))
    heading, n = "", 0
    for m in re.finditer(r"<h[2-4][^>]*>(.*?)</h[2-4]>|<img[^>]*>", noi_dung, re.S):
        if m.group(1) is not None:
            heading = h.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip()
            continue
        tag = m.group(0)
        thuoc_tinh = dict(re.findall(r'(\w+)="([^"]*)"', tag))
        mid = re.search(r"wp-image-(\d+)", tag)
        n += 1
        print("%d. media %s, %sx%s: %s\n   alt: %s\n   thuộc mục: %s" % (
            n, mid.group(1) if mid else "?", thuoc_tinh.get("width", "?"), thuoc_tinh.get("height", "?"),
            thuoc_tinh.get("src", ""), h.unescape(thuoc_tinh.get("alt", "")), heading))
    if not n:
        print("Bài cũ không có ảnh trong nội dung.")
    print("\nDùng lại: ghi ... --nguon website --url-website <src> --media-id <media>. Chỉ chọn ảnh khớp ngữ cảnh đoạn văn mới; "
          "ảnh có logo, chữ, công trình của bên khác thì không dùng.")


def tai(args):
    if not args.url.startswith("https://"):
        sys.exit("Chỉ tải qua https")
    data = get(args.url)
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "wb") as f:
        f.write(data)
    print("Đã tải %d KB: %s" % (len(data) // 1024, args.out))


def chuan_hoa(args):
    """Doi ve JPG rong 820 px, nen ve toi da 200 KB. Cao vuot 800 px: --cat thi cat giua (anh chup), khong thi bao loi (so do phai ve lai)."""
    from PIL import Image
    if not args.out.lower().endswith(".jpg"):
        sys.exit("File ra phải có đuôi .jpg")
    img = Image.open(args.src).convert("RGB")
    if args.vung:
        try:
            x, y, w, h = (int(v) for v in args.vung.split(","))
        except ValueError:
            sys.exit("--vung phải là x,y,rong,cao (số nguyên, px trên ảnh gốc)")
        if x < 0 or y < 0 or x + w > img.width or y + h > img.height:
            sys.exit("Vùng cắt %s vượt ảnh gốc %d x %d" % (args.vung, img.width, img.height))
        img = img.crop((x, y, x + w, y + h))
    if img.width < MIN_RONG:
        sys.exit("Ảnh gốc rộng %d px, nhỏ hơn %d px. Không phóng to ảnh nhỏ, cần ảnh gốc lớn hơn." % (img.width, MIN_RONG))
    img = img.resize((RONG, round(img.height * RONG / img.width)), Image.LANCZOS)
    if img.height > MAX_CAO:
        if not args.cat:
            sys.exit("Sau khi đổi về rộng %d px, ảnh cao %d px, vượt %d px. Vẽ lại với tỷ lệ thấp hơn, hoặc thêm --cat để cắt giữa."
                     % (RONG, img.height, MAX_CAO))
        top = (img.height - MAX_CAO) // 2
        img = img.crop((0, top, RONG, top + MAX_CAO))
    if img.height < MIN_CAO:
        sys.exit("Ảnh cao %d px, thấp hơn %d px. Tạo hoặc vẽ lại với tỷ lệ cao hơn (16:9 cho ra 461 px)." % (img.height, MIN_CAO))
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    quality = 88
    while True:
        img.save(args.out, "JPEG", quality=quality, optimize=True, progressive=True)  # khong giu EXIF
        kb = os.path.getsize(args.out) // 1024
        if kb <= MAX_KB or quality <= 40:
            break
        quality -= 4
    if kb > MAX_KB:
        os.remove(args.out)
        sys.exit("Ảnh vẫn nặng %d KB ở chất lượng %d, vượt %d KB. Giảm chi tiết, bớt nhiễu hoặc chọn ảnh gốc khác." % (kb, quality, MAX_KB))
    print("Đã lưu %s: %d x %d, %d KB, chất lượng %d" % (args.out, img.width, img.height, kb, quality))


def ghi(args):
    cho = {c["ten"]: c for c in doc_cho_anh(args.article)}
    if args.ten not in cho:
        sys.exit("Bài không có chỗ [ẢNH] với tên file %s. Các tên có: %s" % (args.ten, ", ".join(cho)))
    path = os.path.abspath(args.file)
    if not os.path.isfile(path):
        sys.exit("Không thấy file ảnh %s" % args.file)
    if args.nguon == "canva" and not args.prompt:
        sys.exit("Ảnh Canva phải ghi --prompt (prompt đã dùng), để làm lại đúng ý khi bị trả về")
    kiem_chu(args)
    ghi_chu = args.ghi_chu or ""
    if args.nguon == "canva" and "canva" not in ghi_chu.lower():  # ghi chu noi bo cho nguoi duyet, khong len website
        ghi_chu = ("Ảnh tạo bằng AI (Canva). " + ghi_chu).strip()
    if args.nguon == "video":
        if not (args.url_nguon and args.url_nguon.startswith("https://") and args.kenh and args.nen):
            sys.exit("Ảnh video phải có --url-nguon (link https tới video, kèm mốc thời gian), --kenh, --nen")
        args.tac_gia = "%s trên %s" % (args.kenh.strip(), NEN[args.nen])
        if "cắt từ video" not in ghi_chu.lower():
            ghi_chu = ("Ảnh cắt từ video, không phải công trình HLB. " + ghi_chu).strip()
    if args.nguon == "nha-san-xuat":
        if not (args.url_nguon and args.url_nguon.startswith("https://") and args.tac_gia):
            sys.exit("Ảnh trang nhà sản xuất phải có --url-nguon (link https trang sản phẩm của hãng) và --tac-gia (tên hãng)")
        if "trung gian" not in ghi_chu.lower():
            ghi_chu = ("Ảnh từ trang hãng %s, đã cắt bỏ logo, chữ của bên trung gian. " % args.tac_gia.strip() + ghi_chu).strip()
    if args.nguon == "python":
        if args.kieu not in KIEU_PYTHON:
            sys.exit("Ảnh Python phải ghi --kieu so-do (sơ đồ, bảng, biểu đồ, nhãn thông số) hoặc --kieu ghep-anh-that "
                     "(luoi_san_pham, san_pham_va_khong_gian từ ảnh thật). Không vẽ Python thay ảnh sản phẩm hay cảnh thật")
        if args.kieu == "so-do" and not CHO_SO_DO.search(cho[args.ten]["mo_ta"] + " " + cho[args.ten]["alt"]):
            sys.exit("Chỗ ảnh %s không phải sơ đồ, bảng, biểu đồ: cần ảnh thật (website, trang hãng, video, thư viện, "
                     "ghép ảnh thật). Hết nguồn thì để trống, ghi vào \"Cần người dùng làm\"" % args.ten)
    ly_do_doi_ten = (args.ly_do_doi_ten or "").strip()
    if args.nguon != "website" and os.path.basename(path) != args.ten:
        # Ten goi y trong bai ta dieu anh khong the hien (vi du "lap-kin-dung-cach", "than-mang" khi anh la than tron):
        # dat ten moi theo noi dung anh that, ghi ly do (nguoi dung chot 02/12/2026). Khong sua dong [ANH] trong bai.
        if not ly_do_doi_ten:
            sys.exit("Tên file ảnh phải đúng như gợi ý trong bài: %s (đang là %s). Nếu tên gợi ý tả điều ảnh không có, "
                     "đặt tên mới theo nội dung ảnh và ghi --ly-do-doi-ten" % (args.ten, os.path.basename(path)))
        if not TEN_HOP_LE.match(os.path.basename(path)):
            sys.exit("Tên file mới phải là chữ thường không dấu, số, nối bằng hyphen, đuôi .jpg: %s" % os.path.basename(path))
    m = doc_manifest(args.article)
    m["anh"] = [a for a in m["anh"] if a["ten"] != args.ten]  # anh moi hoac lam lai: quay ve cho duyet
    if args.dai_dien:
        for a in m["anh"]:
            a["dai_dien"] = False
    m["anh"].append({
        "ten": args.ten,
        "file": os.path.relpath(path, ROOT).replace("\\", "/"),
        "nguon": args.nguon,
        "alt": args.alt.strip(),
        "chu_thich": args.chu_thich.strip(),
        "mo_ta_media": (args.mo_ta_media or "").strip(),
        "ghi_chu_duoi_anh": (args.ghi_chu_duoi_anh or "").strip(),
        "mo_ta": cho[args.ten]["mo_ta"],
        "url_website": args.url_website,
        "media_id": args.media_id,
        "dai_dien": bool(args.dai_dien),
        "ghi_chu": ghi_chu,
        "prompt": args.prompt or "",
        "tac_gia": args.tac_gia or "",
        "url_nguon": args.url_nguon or "",
        "kieu": args.kieu or "",
        "ly_do_doi_ten": ly_do_doi_ten,
        "khop_ngu_canh": args.khop_ngu_canh.strip(),
        "trang_thai": "cho_duyet",
    })
    os.makedirs(thu_muc(args.article), exist_ok=True)
    with open(manifest_path(args.article), "w", encoding="utf-8") as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
    print("Đã ghi ảnh %s (%s) vào %s" % (args.ten, args.nguon, manifest_path(args.article)))


def kiem_chu(args):
    """Alt, chu thich, mo ta Media do agent viet theo noi dung anh that va ngu canh doan van (chot 01/12/2026)."""
    for ten, gia_tri in (("--alt", args.alt), ("--chu-thich", args.chu_thich),
                         ("--mo-ta-media", getattr(args, "mo_ta_media", None)),
                         ("--ghi-chu-duoi-anh", getattr(args, "ghi_chu_duoi_anh", None))):
        if gia_tri and GACH.search(gia_tri):
            sys.exit("%s có em dash hoặc en dash, chỉ dùng hyphen" % ten)
    if not args.alt.strip() or len(args.alt.strip()) > MAX_ALT:
        sys.exit("--alt trống hoặc quá %d ký tự" % MAX_ALT)
    if not args.chu_thich.strip():
        sys.exit("--chu-thich trống")
    if len((getattr(args, "khop_ngu_canh", None) or "").strip()) < 20:
        sys.exit("--khop-ngu-canh phải nói đoạn văn cần gì và ảnh thật cho thấy gì (người dùng chốt 08/12/2026: ảnh phải "
                 "đúng ngữ cảnh). Ảnh không đúng ý đoạn văn thì không ghi, để trống chỗ ảnh và báo người dùng")


def duyet(args):
    m = doc_manifest(args.article)
    a = next((x for x in m["anh"] if x["ten"] == args.ten), None)
    if not a:
        sys.exit("Danh sách ảnh chưa có %s" % args.ten)
    a["trang_thai"] = args.trang_thai
    a["ghi_chu_duyet"] = args.ghi_chu or ""
    if args.trang_thai == "loai_bo":  # ghi muc chua anh de kiem_tra_bai.py khong bao thieu anh o muc nay
        a["muc"] = next((c["heading"] for c in doc_cho_anh(args.article) if c["ten"] == args.ten), a.get("muc", ""))
        a["dai_dien"] = False
    with open(manifest_path(args.article), "w", encoding="utf-8") as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
    print("%s: %s" % (args.ten, args.trang_thai))


def thu_vien(args):
    """Tim anh da duyet va da tai len website o cac bai khac (canva, nguoi-dung, video) de dung lai,
    khong tao moi, khong tai len lai. So do python gan voi so lieu tung bai nen khong dua vao thu vien."""
    tu = [t for t in re.split(r"\s+", args.tu_khoa.lower()) if t]
    ds = []
    for mf in sorted(glob.glob(os.path.join(ROOT, "anh", "Bai_*", "anh.json"))):
        with open(mf, encoding="utf-8") as f:
            m = json.load(f)
        bai = os.path.basename(os.path.dirname(mf))
        for a in m.get("anh", []):
            if a.get("trang_thai") != "duyet" or a["nguon"] not in ("canva", "nguoi-dung", "video") \
                    or not (a.get("media_id") and a.get("url_da_tai")) or a.get("dung_lai_tu"):
                continue
            chu = " ".join((a["ten"], a.get("mo_ta", ""), a.get("alt", ""), a.get("prompt", ""))).lower()
            diem = sum(1 for t in tu if t in chu)
            if diem:
                ds.append((diem, bai, a))
    if not ds:
        sys.exit("Thư viện chưa có ảnh đã duyệt khớp \"%s\". Làm ảnh mới theo thứ tự nguồn." % args.tu_khoa)
    for diem, bai, a in sorted(ds, key=lambda x: -x[0])[:args.so]:
        print("- %s--%s (%s, khớp %d/%d từ)\n  mô tả: %s\n  file: %s" % (bai, a["ten"], a["nguon"], diem, len(tu),
                                                                       a.get("mo_ta", ""), a["file"]))
    print("\nXem file bằng Read. Ảnh hợp ngữ cảnh: dung-lai <file_bai.md> --ten <tên chỗ ảnh> --tu <bài>--<tên file>")


def dung_lai(args):
    """Chep muc anh da duyet tu bai khac: giu media_id, url_da_tai, sha (wp_draft khong tai lai), nguon va ghi chu
    (van ghi anh minh hoa); alt, mo ta lay theo bai nay. Anh quay ve cho_duyet vi ngu canh doan van khac."""
    cho = {c["ten"]: c for c in doc_cho_anh(args.article)}
    if args.ten not in cho:
        sys.exit("Bài không có chỗ [ẢNH] với tên file %s. Các tên có: %s" % (args.ten, ", ".join(cho)))
    kiem_chu(args)
    bai, _, ten = args.tu.partition("--")
    mf = os.path.join(ROOT, "anh", bai, "anh.json")
    if not os.path.isfile(mf):
        sys.exit("Không thấy %s" % os.path.relpath(mf, ROOT))
    with open(mf, encoding="utf-8") as f:
        goc = next((a for a in json.load(f)["anh"] if a["ten"] == ten), None)
    if not goc or goc.get("trang_thai") != "duyet" or not goc.get("url_da_tai"):
        sys.exit("%s chưa duyệt hoặc chưa tải lên website, không dùng lại được" % args.tu)
    m = doc_manifest(args.article)
    m["anh"] = [a for a in m["anh"] if a["ten"] != args.ten]
    if args.dai_dien:
        for a in m["anh"]:
            a["dai_dien"] = False
    moi = {k: goc.get(k) for k in ("file", "nguon", "media_id", "url_da_tai", "sha_da_tai", "chu_thich_da_ghi",
                                   "ghi_chu", "prompt", "tac_gia", "url_nguon")}
    moi.update(ten=args.ten, alt=args.alt.strip(), chu_thich=args.chu_thich.strip(), mo_ta_media="",
               mo_ta=cho[args.ten]["mo_ta"], url_website=None,
               dai_dien=bool(args.dai_dien), dung_lai_tu=args.tu, khop_ngu_canh=args.khop_ngu_canh.strip(),
               trang_thai="cho_duyet")
    m["anh"].append(moi)
    os.makedirs(thu_muc(args.article), exist_ok=True)
    with open(manifest_path(args.article), "w", encoding="utf-8") as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
    print("Đã dùng lại %s (media %s) cho %s" % (args.tu, goc["media_id"], args.ten))


def kiem(args):
    m = {a["ten"]: a for a in doc_manifest(args.article)["anh"]}
    loi = []
    cho = doc_cho_anh(args.article)
    bo = [c["ten"] for c in cho if (m.get(c["ten"]) or {}).get("trang_thai") == "loai_bo"]
    cho = [c for c in cho if c["ten"] not in bo]  # nguoi dung da loai bo: khong can anh, khong kiem
    m = {t: a for t, a in m.items() if t not in bo}
    co = sum(1 for c in cho if c["ten"] in m)
    def ten_file(c):  # ten file se tai len: ten that cua file anh (co the da doi theo --ly-do-doi-ten), chua co thi ten goi y
        a = m.get(c["ten"])
        return os.path.basename(a["file"]) if a and a.get("nguon") != "website" and a.get("file") else c["ten"]
    slug = slug_bai(args.article)
    if not slug:
        loi.append("Không đọc được slug bài ở phần A (dòng | Slug | ... |), chưa so được tên ảnh với slug bài")
    can_tra = [] if args.khong_web else [ten_file(c)[:-4] if ten_file(c).lower().endswith(".jpg") else ten_file(c)
                                         for c in cho if not (m.get(c["ten"]) or {}).get("url_da_tai")]
    ket_qua_web = slug_trung_website(can_tra)  # anh da tai len thi khong so voi chinh no
    ten_da_gap = set()
    for c in cho:
        tf = ten_file(c)
        goc = tf[:-4] if tf.lower().endswith(".jpg") else tf
        if not TEN_HOP_LE.match(tf):
            loi.append("Tên file phải là chữ thường không dấu, số, nối bằng hyphen, đuôi .jpg: %s" % tf)
        if tf in ten_da_gap:
            loi.append("Tên file bị lặp trong bài: %s" % tf)
        ten_da_gap.add(tf)
        if slug and bo_hau_to(goc) == bo_hau_to(slug):
            loi.append("Tên ảnh %s trùng slug bài (%s). Thêm từ mô tả nội dung ảnh, ví dụ %s-so-do.jpg"
                       % (c["ten"], slug, slug))
        if goc in ket_qua_web:
            trung, khong_kiem = ket_qua_web[goc]
            loi += ["Tên ảnh %s trùng slug đã có trên website: %s" % (c["ten"], t) for t in trung]
            if khong_kiem:
                print("Chưa kiểm tra được slug %s với: %s" % (goc, ", ".join(khong_kiem)))
        a = m.get(c["ten"])
        if not a:
            loi.append("Chưa có ảnh cho %s" % c["ten"])
            continue
        f = os.path.join(ROOT, a["file"])
        if not os.path.isfile(f):
            loi.append("Mất file %s" % a["file"])
        elif a["nguon"] != "website":
            loi += ["%s: %s" % (a["file"], x) for x in loi_chuan(f)]
        if not a["alt"] or len(a["alt"]) > MAX_ALT:
            loi.append("Alt của %s trống hoặc quá %d ký tự" % (c["ten"], MAX_ALT))
        if GACH.search(a["alt"] + a.get("chu_thich", "") + a.get("mo_ta_media", "") + a.get("ghi_chu_duoi_anh", "")):
            loi.append("Alt, chú thích hoặc mô tả Media của %s có em dash hoặc en dash, chỉ dùng hyphen" % c["ten"])
        if a["nguon"] == "video" and not (a.get("url_nguon") and a.get("tac_gia")):
            loi.append("%s là ảnh cắt từ video nhưng thiếu link video hoặc tên kênh (ghi lại với --url-nguon, --kenh, --nen)"
                       % c["ten"])
        if a["nguon"] == "nha-san-xuat" and not (a.get("url_nguon") and a.get("tac_gia")):
            loi.append("%s là ảnh trang nhà sản xuất nhưng thiếu link trang hãng hoặc tên hãng (--url-nguon, --tac-gia)" % c["ten"])
        if a["nguon"] == "python" and a.get("kieu") != "ghep-anh-that" and not CHO_SO_DO.search(c["mo_ta"] + " " + c["alt"]):
            loi.append("%s vẽ bằng Python nhưng chỗ ảnh này cần ảnh thật (sản phẩm, không gian). Lấy từ website, trang hãng, "
                       "video, hoặc ghép ảnh thật; hết nguồn thì để trống và ghi \"Cần người dùng làm\"" % c["ten"])
        if a["nguon"] == "website" and not a.get("url_website"):
            loi.append("%s nguồn website nhưng thiếu url_website" % c["ten"])
    if sum(1 for a in m.values() if a.get("dai_dien")) > 1:
        loi.append("Có hơn một ảnh đại diện")
    chua = [t for t, a in m.items() if not a.get("khop_ngu_canh")]
    if chua:  # anh ghi truoc 08/12/2026: chi nhac, khong chan
        print("Chưa ghi đối chiếu ngữ cảnh (--khop-ngu-canh), xem lại ảnh có đúng ý đoạn văn: " + ", ".join(chua))
    if loi:
        print("CHƯA ĐỦ ẢNH: %d/%d chỗ [ẢNH] đã có ảnh" % (co, len(cho)))
        for x in loi:
            print("- " + x)
        sys.exit(1)
    print("Đủ ảnh: %d/%d, đúng chuẩn JPG %d-%d x %d-%d px, alt hợp lệ, tên ảnh không trùng slug.%s"
          % (co, len(cho), MIN_RONG, MAX_RONG, MIN_CAO, MAX_CAO,
             " Người dùng đã loại bỏ %d ảnh: %s." % (len(bo), ", ".join(bo)) if bo else ""))
    don_goc(args.article, m)


def don_goc(article, m):
    """Đủ ảnh thì xóa thư mục làm việc _goc/ (ảnh gốc khổ lớn, bản xem trước), không lưu lại."""
    goc = os.path.join(os.path.dirname(manifest_path(article)), "_goc")
    if not os.path.isdir(goc):
        return
    goc_rel = os.path.relpath(goc, ROOT).replace("\\", "/") + "/"
    if any(a["file"].startswith(goc_rel) for a in m.values()):
        print("Giữ %s vì danh sách ảnh còn trỏ vào đây" % goc_rel)
        return
    import shutil
    shutil.rmtree(goc)
    print("Đã xóa ảnh gốc trong %s (không cần lưu)" % goc_rel)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(allow_abbrev=False)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("liet-ke"); p.add_argument("article"); p.set_defaults(func=liet_ke)
    p = sub.add_parser("phan-loai"); p.add_argument("article"); p.set_defaults(func=phan_loai)
    p = sub.add_parser("san-pham"); p.add_argument("slug"); p.set_defaults(func=san_pham)
    p = sub.add_parser("anh-bai-cu"); p.add_argument("bai"); p.set_defaults(func=anh_bai_cu)
    p = sub.add_parser("tai"); p.add_argument("url"); p.add_argument("out"); p.set_defaults(func=tai)
    p = sub.add_parser("chuan-hoa"); p.add_argument("src"); p.add_argument("out")
    p.add_argument("--cat", action="store_true", help="cat giua khi anh qua cao (chi dung cho anh chup)")
    p.add_argument("--vung", help="x,y,rong,cao: cat vung tren anh goc truoc khi doi kich thuoc (khung video)")
    p.set_defaults(func=chuan_hoa)
    p = sub.add_parser("ghi"); p.add_argument("article"); p.add_argument("--ten", required=True)
    p.add_argument("--file", required=True); p.add_argument("--nguon", required=True, choices=NGUON)
    p.add_argument("--url-website"); p.add_argument("--media-id", type=int)
    p.add_argument("--alt", required=True, help="alt theo noi dung anh that va doan van, toi da 125 ky tu")
    p.add_argument("--chu-thich", required=True, help="chu thich hien duoi anh, dung noi dung anh va ngu canh doan van")
    p.add_argument("--mo-ta-media", help="mo ta trong thu vien Media; bo trong thi dung chu thich")
    p.add_argument("--ghi-chu-duoi-anh", help="luu y cho nguoi dung ve anh (nguon, ngay lay so lieu, nghi van). Khong vao "
                   "ban nhap: wp_draft in o muc LUU Y truoc khi dang (chot 08/12/2026). Khong viet ghi chu vao trong anh")
    p.add_argument("--khop-ngu-canh", required=True, help="doi chieu: doan van chua anh noi gi, anh that cho thay gi, vi sao "
                   "khop. Anh khong dung y doan van (khac model, khac canh) thi khong ghi, de trong va bao nguoi dung")
    p.add_argument("--ly-do-doi-ten", help="ten goi y trong bai ta dieu anh khong the hien: dat ten file moi theo noi dung "
                   "anh, ghi ly do o day")
    p.add_argument("--dai-dien", action="store_true"); p.add_argument("--ghi-chu"); p.add_argument("--prompt")
    p.add_argument("--tac-gia", help="ten tac gia anh (nguoi-dung); anh video tu ghi tu --kenh, --nen")
    p.add_argument("--url-nguon", help="anh video: link video co moc thoi gian; anh nha-san-xuat: link trang san pham cua hang")
    p.add_argument("--kieu", choices=KIEU_PYTHON, help="anh python: so-do (so do, bang, bieu do) hoac ghep-anh-that")
    p.add_argument("--kenh", help="anh video: ten kenh, tai khoan dang video")
    p.add_argument("--nen", choices=tuple(NEN), help="anh video: nen tang")
    p.set_defaults(func=ghi)
    p = sub.add_parser("thu-vien"); p.add_argument("tu_khoa"); p.add_argument("--so", type=int, default=6)
    p.set_defaults(func=thu_vien)
    p = sub.add_parser("dung-lai"); p.add_argument("article"); p.add_argument("--ten", required=True)
    p.add_argument("--tu", required=True, help="<bai>--<ten file> lay tu lenh thu-vien")
    p.add_argument("--alt", required=True, help="alt theo noi dung anh va doan van cua bai nay")
    p.add_argument("--chu-thich", required=True, help="chu thich theo ngu canh doan van cua bai nay")
    p.add_argument("--khop-ngu-canh", required=True, help="doan van bai nay noi gi, anh cho thay gi, vi sao khop")
    p.add_argument("--dai-dien", action="store_true", help="dat lam anh dai dien"); p.set_defaults(func=dung_lai)
    p = sub.add_parser("kiem"); p.add_argument("article")
    p.add_argument("--khong-web", action="store_true", help="bo qua so ten anh voi slug tren website (khi khong co mang)")
    p.set_defaults(func=kiem)
    p = sub.add_parser("duyet"); p.add_argument("article"); p.add_argument("--ten", required=True)
    p.add_argument("--trang-thai", required=True, choices=("duyet", "lam_lai", "loai_bo", "cho_duyet")); p.add_argument("--ghi-chu")
    p.set_defaults(func=duyet)
    for _sp in sub.choices.values():  # lenh con khong ke thua allow_abbrev: chan viet tat --pos, --bo...
        _sp.allow_abbrev = False
    args = ap.parse_args()
    if getattr(args, "article", None):
        args.article = duong_dan.tim_bai(args.article)
    args.func(args)


if __name__ == "__main__":
    main()

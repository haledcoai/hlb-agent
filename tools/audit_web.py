"""Audit website denlednhaxuongcaocap.com: noi dung + tu khoa, SEO on-page, ky thuat (nguoi dung chot 10/12/2026).

Cach dung:
  python tools/audit_web.py                    # toan site: bai blog, danh muc, san pham
  python tools/audit_web.py blog               # mot phan: blog | danh-muc | san-pham (ghi nhieu phan duoc)
  python tools/audit_web.py <url>              # mot trang (khong xet trang mo coi, khong so trung nghia toan site)
  python tools/audit_web.py --khong-embed      # bo phan so nghia bang EmbeddingGemma 2 (chay nhanh)
  python tools/audit_web.py --lam-moi          # tai lai HTML, khong dung bo dem (mac dinh dem 12 gio)
  python tools/audit_web.py --khong-link-ngoai # khong mo link ra website khac

Chi DOC website (REST API cong khai, Store API, HTML cong khai), khong ghi gi len website.
Noi dung tung trang lay tu REST (bai: content, danh muc: description, san pham: description + short_description);
the head (title, meta, canonical, robots, schema) va moi link tren trang lay tu HTML that.
Chuan SEO dung lai hang so cua tools/kiem_tra_bai.py (title, H1 55-65 ky tu; meta 150-155; danh muc 2-6 link noi bo).

Ket qua: .audit/<yyyy-mm-dd>.json (moi loi mot dong, so voi lan truoc: moi / con / da_het).
Dua len Bang dieu phoi: python dieu_phoi/audit_len_bang.py (tab Audit).
So nghia: EmbeddingGemma 2 (google/embeddinggemma-2, can HF_TOKEN da chap nhan giay phep Gemma), float32 tren CPU.
"""
import argparse
import concurrent.futures
import datetime
import hashlib
import html
import html.parser
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kiem_tra_bai as ktb  # noqa: E402  (chuan SEO dung chung, khong chep lai)

SITE = "https://denlednhaxuongcaocap.com"
HOST = "denlednhaxuongcaocap.com"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, ".audit")
CACHE = os.path.join(OUT, "cache")
EMBED = os.path.join(OUT, "embed.npz")
UA = {"User-Agent": "HLB-audit/1.0"}
MODEL = "google/embeddinggemma-2"
# Nguong so nghia (cosine, prompt STS, 1.024 token). Chinh 10/12/2026 theo 264 bai blog: bai cung nganh deu tu 0,85
# tro len; tu 0,95 (30 cap) la cap tranh tu khoa that (bang gia / bao gia cung san pham), 0,90-0,95 chu yeu la bai
# cung mau khac tinh, khac cong suat.
TRUNG_NGHIA = 0.95   # tu nguong nay: hai trang tra loi cung mot y dinh tim kiem, de an tu khoa cua nhau
GOI_Y_LINK = 0.90    # tu nguong nay, hai trang chua link nhau: goi y lien ket noi bo (toi da 3 goi y moi bai)
BLOG_IT_CHU = 300    # bai blog duoi so chu nay: noi dung mong
DEM_GIO = 12         # bo dem HTML
# Token moi trang dua vao mo hinh. 8.192 token tren CPU mat ~50 giay/trang (chu y tinh theo binh phuong do dai);
# 1.024 token (title + khoang 700 chu dau) du noi chu de trang, nhanh hon nhieu (10/12/2026).
TOI_DA_TOKEN = 1024

LOAI = {"blog": "blog", "danh-muc": "danh_muc", "san-pham": "san_pham"}
MUC_SO = {"cao": 0, "vua": 1, "thap": 2}


def gio_vn():
    return datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=7)))


def get(url, as_json=True, timeout=30):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        body = r.read().decode("utf-8", "replace")
    return json.loads(body) if as_json else body


def chuan_url(u):
    """URL de so sanh: bo #, bo query, bo / cuoi, chu thuong host."""
    p = urllib.parse.urlsplit(u)
    path = urllib.parse.unquote(p.path).rstrip("/") or "/"
    return "%s://%s%s" % (p.scheme or "https", (p.netloc or HOST).lower(), path)


def la_noi_bo(u):
    return urllib.parse.urlsplit(u).netloc.lower() in ("", HOST, "www." + HOST)


# ---------- Danh sach trang ----------

def ds_trang(loai_can):
    trang = []
    if "blog" in loai_can:
        page = 1
        while True:
            res = get(SITE + "/wp-json/wp/v2/posts?status=publish&per_page=100&page=%d"
                      "&_fields=id,link,title,content" % page)
            for p in res:
                trang.append({"loai": "blog", "id": p["id"], "url": p["link"],
                              "ten": html.unescape(p["title"]["rendered"]), "noi_dung": p["content"]["rendered"]})
            if len(res) < 100:
                break
            page += 1
    if "danh_muc" in loai_can:
        page = 1
        while True:
            res = get(SITE + "/wp-json/wp/v2/product_cat?per_page=100&page=%d"
                      "&_fields=id,link,name,count,description" % page)
            for c in res:
                if c.get("count", 0) == 0 and not c.get("description"):
                    continue  # danh muc rong, khong co trang that
                trang.append({"loai": "danh_muc", "id": c["id"], "url": c["link"],
                              "ten": html.unescape(c["name"]), "noi_dung": c.get("description") or ""})
            if len(res) < 100:
                break
            page += 1
    if "san_pham" in loai_can:
        page = 1
        while True:
            res = get(SITE + "/wp-json/wc/store/v1/products?per_page=100&page=%d" % page)
            for p in res:
                trang.append({"loai": "san_pham", "id": p["id"], "url": p["permalink"],
                              "ten": html.unescape(p["name"]),
                              "noi_dung": (p.get("short_description") or "") + "\n" + (p.get("description") or "")})
            if len(res) < 100:
                break
            page += 1
    return trang


# ---------- Tai va doc HTML ----------

def tai_html(url, lam_moi):
    os.makedirs(CACHE, exist_ok=True)
    f = os.path.join(CACHE, hashlib.sha1(url.encode()).hexdigest()[:16] + ".json")
    if not lam_moi and os.path.exists(f) and time.time() - os.path.getmtime(f) < DEM_GIO * 3600:
        with open(f, encoding="utf-8") as fh:
            return json.load(fh)
    kq = {"url": url, "status": 0, "final": url, "html": ""}
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
            kq.update(status=r.status, final=r.geturl(), html=r.read().decode("utf-8", "replace"))
    except urllib.error.HTTPError as e:
        kq["status"] = e.code
    except (urllib.error.URLError, OSError) as e:
        kq["loi"] = str(e)[:200]
    with open(f, "w", encoding="utf-8") as fh:
        json.dump(kq, fh, ensure_ascii=False)
    return kq


class DocTrang(html.parser.HTMLParser):
    """Lay title, meta, canonical, H1, link, anh, JSON-LD, chu (khong tinh script/style)."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title, self.meta, self.robots, self.canonical = "", None, "", None
        self.h1, self.links, self.imgs, self.ldjson = [], [], [], []
        self.chu = []
        self._in = None
        self._buf = []
        self._bo = 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ("script", "style", "noscript"):
            if tag == "script" and a.get("type") == "application/ld+json":
                self._in, self._buf = "ld", []
            else:
                self._bo += 1
        elif tag == "title":
            self._in, self._buf = "title", []
        elif tag == "h1":
            self._in, self._buf = "h1", []
        elif tag == "meta":
            n = (a.get("name") or "").lower()
            if n == "description":
                self.meta = a.get("content") or ""
            elif n == "robots":
                self.robots = (a.get("content") or "").lower()
        elif tag == "link" and "canonical" in (a.get("rel") or "").lower().split():
            self.canonical = a.get("href")
        elif tag == "a" and a.get("href"):
            self.links.append(a["href"])
        elif tag == "img":
            self.imgs.append((a.get("src") or a.get("data-src") or "", a.get("alt")))

    def handle_endtag(self, tag):
        if tag in ("script", "style", "noscript"):
            if self._in == "ld" and tag == "script":
                self.ldjson.append("".join(self._buf))
                self._in = None
            elif self._bo:
                self._bo -= 1
        elif tag == "title" and self._in == "title":
            self.title = " ".join("".join(self._buf).split())
            self._in = None
        elif tag == "h1" and self._in == "h1":
            self.h1.append(" ".join("".join(self._buf).split()))
            self._in = None

    def handle_data(self, data):
        if self._in:
            self._buf.append(data)
        if not self._bo:
            self.chu.append(data)


def doc(h):
    p = DocTrang()
    try:
        p.feed(h)
    except Exception:  # HTML hong: dung phan doc duoc
        pass
    return p


def loai_schema(ldjson):
    types = set()
    for s in ldjson:
        types.update(re.findall(r'"@type"\s*:\s*"([A-Za-z]+)"', s))
    return types


def so_chu(text):
    return len(re.findall(r"\w+", text))


# ---------- Ghi loi ----------

class SoLoi:
    def __init__(self):
        self.ds = []

    def them(self, t, ma, mang, muc, mo_ta, goi_y="", giao_duoc=False, them=None):
        url = t["url"] if t else SITE
        doc_id = hashlib.sha1(("%s|%s|%s" % (chuan_url(url), ma, (them or {}).get("khoa", ""))).encode()).hexdigest()[:12]
        self.ds.append({"id": doc_id, "ma": ma, "url": url, "id_wp": t.get("id") if t else None,
                        "loai_trang": t["loai"] if t else "site", "ten": t.get("ten", "") if t else "",
                        "mang": mang, "muc": muc, "mo_ta": mo_ta, "goi_y": goi_y,
                        "giao_duoc": bool(giao_duoc and t and t["loai"] in ("blog", "danh_muc")),
                        **({k: v for k, v in (them or {}).items() if k != "khoa"})})


# ---------- Kiem tra tung trang ----------

def kiem_seo(L, t, p, ndp):
    loai = t["loai"]
    sp = loai == "san_pham"  # trang san pham do theme sinh title/meta, chuan du an viet cho blog/danh muc: muc nhe hon
    title = p.title
    if not title:
        L.them(t, "title_thieu", "seo", "cao", "Trang không có thẻ title.", "Điền SEO title trong Rank Math.")
    elif not ktb.TIEU_DE[0] <= len(title) <= ktb.TIEU_DE[1]:
        L.them(t, "title_do_dai", "seo", "thap" if sp else "vua",
               "SEO title dài %d ký tự, chuẩn dự án %d-%d: %s" % (len(title), ktb.TIEU_DE[0], ktb.TIEU_DE[1], title),
               "Sửa SEO title trong Rank Math cho vừa %d-%d ký tự, giữ từ khóa chính ở đầu." % ktb.TIEU_DE,
               giao_duoc=True)
    meta = p.meta
    if not meta:
        L.them(t, "meta_thieu", "seo", "vua" if sp else "cao", "Trang không có meta description.",
               "Điền meta description trong Rank Math, %d-%d ký tự, từ khóa chính ở đầu." % (ktb.META_MIN, ktb.META_MAX),
               giao_duoc=True)
    elif not ktb.META_MIN <= len(meta) <= ktb.META_MAX:
        L.them(t, "meta_do_dai", "seo", "thap",
               "Meta description dài %d ký tự, chuẩn dự án %d-%d." % (len(meta), ktb.META_MIN, ktb.META_MAX),
               "Viết lại meta description trong Rank Math cho vừa độ dài, có từ gợi hành động.", giao_duoc=True)
    if len(p.h1) != 1:
        L.them(t, "h1_so_luong", "seo", "vua",
               "Trang có %d thẻ H1, cần đúng 1." % len(p.h1) + (" (" + " | ".join(p.h1[:3]) + ")" if p.h1 else ""),
               "Kiểm tra theme hoặc nội dung: giữ một H1 là tên trang.")
    elif loai == "blog" and not ktb.TIEU_DE[0] <= len(p.h1[0]) <= ktb.TIEU_DE[1]:
        L.them(t, "h1_do_dai", "seo", "thap", "H1 dài %d ký tự, chuẩn dự án %d-%d: %s"
               % (len(p.h1[0]), ktb.TIEU_DE[0], ktb.TIEU_DE[1], p.h1[0]), "Sửa tiêu đề bài.", giao_duoc=True)
    if p.canonical is None:
        L.them(t, "canonical_thieu", "seo", "vua", "Trang không có thẻ canonical.", "Bật canonical trong Rank Math.")
    elif chuan_url(urllib.parse.urljoin(t["url"], p.canonical)) != chuan_url(t["url"]):
        L.them(t, "canonical_khac", "seo", "cao", "Canonical trỏ sang trang khác: %s" % p.canonical,
               "Nếu không cố ý gộp trang, sửa canonical về chính URL này.")
    types = loai_schema(p.ldjson)
    can = {"blog": ("BlogPosting", "Article", "NewsArticle"), "san_pham": ("Product",),
           "danh_muc": ("CollectionPage",)}[loai]
    if not types.intersection(can):
        L.them(t, "schema_thieu", "seo", "vua" if loai == "san_pham" else "thap",
               "Thiếu schema %s (đang có: %s)." % (can[0], ", ".join(sorted(types)) or "không có"),
               "Bật schema %s trong Rank Math cho loại trang này." % can[0])
    # Anh trong noi dung (khong tinh anh giao dien lap lai moi trang)
    thieu_alt = [s for s, alt in ndp.imgs if not (alt or "").strip()]
    if thieu_alt:
        L.them(t, "alt_thieu", "seo", "vua", "%d ảnh trong nội dung thiếu alt: %s"
               % (len(thieu_alt), ", ".join(os.path.basename(urllib.parse.urlsplit(s).path) for s in thieu_alt[:4])),
               "Thêm alt mô tả ảnh, có từ khóa phụ khi tự nhiên (file 1).", giao_duoc=True)
    # Link noi bo trong noi dung
    noi_bo = {chuan_url(urllib.parse.urljoin(t["url"], u)) for u in ndp.links
              if la_noi_bo(urllib.parse.urljoin(t["url"], u)) and not u.startswith(("#", "mailto:", "tel:"))}
    noi_bo.discard(chuan_url(t["url"]))
    lien_he = {u for u in noi_bo if "lien-he" in u}
    n = len(noi_bo - lien_he)
    if loai == "danh_muc" and ndp.chu_so >= 80 and not 2 <= n <= 6:
        L.them(t, "link_dm", "seo", "vua", "Mô tả danh mục có %d link nội bộ, chuẩn dự án 2-6." % n,
               "Thêm hoặc bớt link tới bài blog liên quan, danh mục công suất gần.", giao_duoc=True)
    if loai == "blog" and n == 0:
        L.them(t, "link_blog_0", "seo", "vua", "Bài không có link nội bộ nào trong nội dung.",
               "Thêm link tới danh mục sản phẩm và bài liên quan.", giao_duoc=True)
    return noi_bo


def kiem_noi_dung_mong(L, t, ndp):
    if t["loai"] == "blog" and ndp.chu_so < BLOG_IT_CHU:
        L.them(t, "noi_dung_mong", "noi_dung", "vua", "Bài chỉ có %d chữ, nội dung mỏng." % ndp.chu_so,
               "Viết lại bài theo quy trình blog.", giao_duoc=True)
    if t["loai"] == "danh_muc" and ndp.chu_so < 50:
        L.them(t, "dm_khong_mo_ta", "noi_dung", "vua", "Danh mục gần như không có mô tả (%d chữ)." % ndp.chu_so,
               "Giao Agent Danh mục viết nội dung danh mục.", giao_duoc=True)


# ---------- Ky thuat ----------

def mo_link(url, lan=0):
    """(status, url dich). HEAD truoc, may chu tu choi HEAD thi GET. Khong mo duoc, 429, 503 thi thu lai mot lan."""
    kq = _mo_link(url)
    if lan == 0 and kq[0] in (0, 429, 503):
        time.sleep(3)
        return mo_link(url, 1)
    return kq


def _mo_link(url):
    for method in ("HEAD", "GET"):
        try:
            req = urllib.request.Request(url, headers=UA, method=method)
            with urllib.request.urlopen(req, timeout=10) as r:
                return r.status, r.geturl()
        except urllib.error.HTTPError as e:
            if method == "HEAD" and e.code in (403, 405, 501):
                continue
            return e.code, url
        except (urllib.error.URLError, OSError, ValueError):
            if method == "HEAD":
                continue
            return 0, url
    return 0, url


def doc_sitemap():
    urls, hang = set(), [SITE + "/sitemap_index.xml"]
    da = set()
    while hang:
        u = hang.pop()
        if u in da:
            continue
        da.add(u)
        try:
            x = get(u, as_json=False)
        except Exception:
            if u.endswith("sitemap_index.xml"):
                return None
            continue
        for loc in re.findall(r"<loc>\s*([^<]+?)\s*</loc>", x):
            loc = html.unescape(loc)
            if loc.endswith(".xml"):
                hang.append(loc)
            else:
                urls.add(loc)
    return urls


# ---------- So nghia (EmbeddingGemma 2) ----------

def vector_trang(trang, model_id):
    """Vector moi trang, chi tinh lai trang doi noi dung (khoa = sha1 cua chu dua vao)."""
    import numpy as np
    try:
        from sentence_transformers import SentenceTransformer
    except ImportError:
        return None, "Chưa cài sentence-transformers"
    cu = {}
    if os.path.exists(EMBED):
        z = np.load(EMBED, allow_pickle=False)
        cu = {k: v for k, v in zip(z["khoa"], z["vec"])}
    vao = []
    for t in trang:
        text = "title: %s | text: %s" % (t["ten"], t["chu"][:TOI_DA_TOKEN * 5])
        vao.append((hashlib.sha1(("%s|%d|%s" % (model_id, TOI_DA_TOKEN, text)).encode()).hexdigest(), text))
    can_tinh = [(k, s) for k, s in vao if k not in cu]
    if can_tinh:
        try:
            import torch
            m = SentenceTransformer(model_id, device="cpu", model_kwargs={"torch_dtype": torch.float32},
                                    token=os.environ.get("HF_TOKEN"))
        except Exception as e:  # thieu token, chua chap nhan giay phep, mat mang
            return None, "Không tải được %s: %s" % (model_id, str(e).splitlines()[0][:200])
        m.max_seq_length = TOI_DA_TOKEN
        try:
            vecs = m.encode([s for _, s in can_tinh], prompt_name="STS", normalize_embeddings=True,
                            batch_size=4, show_progress_bar=True)
        except (KeyError, ValueError):  # ban model khong co prompt STS
            vecs = m.encode([s for _, s in can_tinh], normalize_embeddings=True, batch_size=4, show_progress_bar=True)
        for (k, _), v in zip(can_tinh, vecs):
            cu[k] = v
        if np.isnan(np.asarray(vecs)).any():
            return None, "Vector có NaN (sai kiểu số), không dùng kết quả so nghĩa"
        np.savez(EMBED, khoa=np.array(list(cu)), vec=np.stack(list(cu.values())))
    return np.stack([cu[k] for k, _ in vao]), None


def kiem_trung_nghia(L, trang, model_id, link_ra):
    import numpy as np
    dung = [t for t in trang if t["loai"] in ("blog", "danh_muc") and t["chu_so"] >= 80]
    if len(dung) < 2:
        return "Ít hơn 2 trang đủ chữ để so nghĩa"
    V, loi = vector_trang(dung, model_id)
    if V is None:
        return loi
    S = V @ V.T
    goi_y = {}
    for i in range(len(dung)):
        for j in range(i + 1, len(dung)):
            a, b, s = dung[i], dung[j], float(S[i, j])
            if s >= TRUNG_NGHIA:
                hai = sorted([a, b], key=lambda x: x["url"])
                muc = "cao" if a["loai"] == b["loai"] or "blog" in (a["loai"], b["loai"]) else "vua"
                L.them(hai[0], "trung_nghia", "noi_dung", muc,
                       "Gần nghĩa %.2f với %s \"%s\": hai trang có thể đang tranh cùng từ khóa."
                       % (s, "bài" if hai[1]["loai"] == "blog" else "danh mục", hai[1]["ten"]),
                       "Chọn một trang giữ từ khóa, trang còn lại đổi góc (giá, cách chọn, so sánh) hoặc gộp và 301. "
                       "Hai bài cố ý khác tỉnh, khác công suất thì bấm Bỏ qua. "
                       "Bài blog không cạnh tranh từ khóa của danh mục (cham_danh_muc.md S5).",
                       giao_duoc=True, them={"khoa": hai[1]["url"], "url_2": hai[1]["url"], "do_giong": round(s, 3)})
            elif s >= GOI_Y_LINK:
                for x, y in ((a, b), (b, a)):
                    if chuan_url(y["url"]) not in link_ra.get(x["url"], set()) and x["loai"] == "blog":
                        goi_y.setdefault(x["url"], []).append((s, x, y))
    for ds in goi_y.values():
        for s, x, y in sorted(ds, key=lambda z: -z[0])[:3]:
            L.them(x, "goi_y_link", "noi_dung", "thap",
                   "Gần nghĩa %.2f với %s \"%s\" nhưng chưa link tới." % (s, "bài" if y["loai"] == "blog" else "danh mục",
                                                                      y["ten"]),
                   "Thêm một link nội bộ tới %s ở đoạn liên quan." % y["url"], giao_duoc=True,
                   them={"khoa": y["url"], "url_2": y["url"], "do_giong": round(s, 3)})
    return None


# ---------- Chay ----------

def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(allow_abbrev=False)
    ap.add_argument("pham_vi", nargs="*", help="blog | danh-muc | san-pham | <url>; bo trong la toan site")
    ap.add_argument("--khong-embed", action="store_true")
    ap.add_argument("--khong-link-ngoai", action="store_true")
    ap.add_argument("--lam-moi", action="store_true")
    ap.add_argument("--model", default=MODEL)
    ap.add_argument("--token", type=int, default=None, help="token moi trang cho mo hinh (mac dinh TOI_DA_TOKEN)")
    ap.add_argument("--ra", help="file JSON ket qua (mac dinh .audit/<ngay>.json)")
    a = ap.parse_args()
    global TOI_DA_TOKEN
    TOI_DA_TOKEN = a.token or TOI_DA_TOKEN
    a.pham_vi = [x if x.startswith("http") else x.lower() for x in a.pham_vi]

    urls_chon = [x for x in a.pham_vi if x.startswith("http")]
    sai = [x for x in a.pham_vi if not x.startswith("http") and x not in LOAI]
    if sai:
        sys.exit("Phạm vi không hiểu: %s. Dùng blog, danh-muc, san-pham hoặc một link." % ", ".join(sai))
    loai_can = {LOAI[x] for x in a.pham_vi if x in LOAI} or set(LOAI.values())
    toan_site = not a.pham_vi

    bat_dau = time.time()
    print("Đọc danh sách trang...", flush=True)
    trang = ds_trang(set(LOAI.values()) if urls_chon else loai_can)
    if urls_chon:
        chon = {chuan_url(u) for u in urls_chon}
        trang = [t for t in trang if chuan_url(t["url"]) in chon]
        if not trang:
            sys.exit("Không thấy link này trong bài blog, danh mục hay sản phẩm đang đăng.")
    print("%d trang: %s" % (len(trang), ", ".join("%s %d" % (k, sum(t["loai"] == k for t in trang))
                                                   for k in ("blog", "danh_muc", "san_pham"))), flush=True)

    print("Tải HTML...", flush=True)
    with concurrent.futures.ThreadPoolExecutor(8) as ex:
        pages = list(ex.map(lambda t: tai_html(t["url"], a.lam_moi), trang))

    L = SoLoi()
    link_ra, moi_link, parsed = {}, {}, {}
    for t, pg in zip(trang, pages):
        ndp = doc(t["noi_dung"])
        t["chu"] = " ".join(" ".join(ndp.chu).split())
        t["chu_so"] = ndp.chu_so = so_chu(t["chu"])
        if pg["status"] != 200 or not pg["html"]:
            L.them(t, "trang_loi", "ky_thuat", "cao", "Trang trả về HTTP %s%s." % (pg["status"], " (" + pg.get("loi", "") + ")"
                                                                                 if pg.get("loi") else ""),
                   "Kiểm tra trang trong wp-admin.")
            continue
        if chuan_url(pg["final"]) != chuan_url(t["url"]):
            L.them(t, "trang_chuyen_huong", "ky_thuat", "vua", "Link của trang chuyển hướng sang %s." % pg["final"],
                   "Sửa permalink hoặc link nội bộ trỏ thẳng URL đích.")
        p = parsed[t["url"]] = doc(pg["html"])
        if "noindex" in p.robots:
            L.them(t, "noindex", "ky_thuat", "cao", "Trang đang để noindex: Google không đưa trang lên kết quả.",
                   "Nếu không cố ý, bỏ noindex trong Rank Math.")
        link_ra[t["url"]] = kiem_seo(L, t, p, ndp)
        kiem_noi_dung_mong(L, t, ndp)
        for u in p.links:
            full = urllib.parse.urljoin(t["url"], u.strip())
            if not full.startswith("http"):
                continue
            if la_noi_bo(full) and ("/wp-admin" in full or "/?s=" in full or "add-to-cart" in full):
                continue
            moi_link.setdefault(full.split("#")[0], set()).add(t["url"])

    # Link hong, chuyen huong (moi link tren cac trang da quet)
    trang_da_tai = {chuan_url(t["url"]): (pg["status"], pg["final"]) for t, pg in zip(trang, pages)}
    dem_link = {}
    f_link = os.path.join(CACHE, "links.json")
    if not a.lam_moi and os.path.exists(f_link) and time.time() - os.path.getmtime(f_link) < DEM_GIO * 3600:
        with open(f_link, encoding="utf-8") as fh:
            dem_link = {k: tuple(v) for k, v in json.load(fh).items()}
    kq_link = {}
    for u in moi_link:
        if la_noi_bo(u) and chuan_url(u) in trang_da_tai and not urllib.parse.urlsplit(u).query:
            st, fin = trang_da_tai[chuan_url(u)]
            kq_link[u] = (st, u if chuan_url(fin) == chuan_url(u) else fin)
        elif u in dem_link:
            kq_link[u] = dem_link[u]
    can_mo = [u for u in moi_link if u not in kq_link and (la_noi_bo(u) or not a.khong_link_ngoai)]
    print("Mở %d link (%d link dùng lại kết quả đã có)..." % (len(can_mo), len(kq_link)), flush=True)
    with concurrent.futures.ThreadPoolExecutor(6) as ex:
        moi = dict(zip(can_mo, ex.map(mo_link, can_mo)))
    kq_link.update(moi)
    dem_link.update({u: v for u, v in moi.items() if v[0]})
    with open(f_link, "w", encoding="utf-8") as fh:
        json.dump(dem_link, fh)
    by_url = {t["url"]: t for t in trang}
    for u, (status, final) in kq_link.items():
        nguon = sorted(moi_link[u])
        noi_bo = la_noi_bo(u)
        if status in (404, 410) or (status >= 500) or (status == 0 and noi_bo):
            for src in nguon[:20]:
                if src not in by_url:
                    continue
                L.them(by_url[src], "link_hong", "ky_thuat", "cao" if noi_bo and status else "vua",
                       "Link %s %s (HTTP %s)." % ("nội bộ" if noi_bo else "ra ngoài", u, status or "không mở được"),
                       "Sửa hoặc bỏ link này.", them={"khoa": u, "url_2": u})
        elif noi_bo and chuan_url(final) != chuan_url(u) and not urllib.parse.urlsplit(u).query:
            for src in nguon[:20]:
                if src not in by_url:
                    continue
                L.them(by_url[src], "link_chuyen_huong", "ky_thuat", "thap",
                       "Link nội bộ %s chuyển hướng sang %s." % (u, final), "Đổi link sang URL đích.",
                       them={"khoa": u, "url_2": final})

    ghi_chu = []
    if toan_site:
        # Trang mo coi: khong bai, danh muc, san pham, trang chu nao link toi (ke ca menu). Trang luu tru (/tu-van/,
        # /du-an/ phan trang) khong quet, nen trang chi vao duoc qua trang luu tru van tinh la mo coi.
        chu = tai_html(SITE + "/", a.lam_moi)
        for u in doc(chu["html"]).links if chu["html"] else []:
            full = urllib.parse.urljoin(SITE + "/", u.strip())
            if full.startswith("http"):
                moi_link.setdefault(full.split("#")[0], set()).add(SITE + "/")
        co_link_toi = {chuan_url(u) for u, srcs in moi_link.items() if la_noi_bo(u)
                       for s in srcs if chuan_url(s) != chuan_url(u)}
        for t in trang:
            if chuan_url(t["url"]) not in co_link_toi:
                L.them(t, "mo_coi", "ky_thuat", "thap" if t["loai"] == "san_pham" else "vua",
                       "Trang mồ côi: không bài, danh mục, sản phẩm hay trang chủ nào link tới (chỉ vào được qua "
                       "trang lưu trữ, sitemap).",
                       "Thêm link từ danh mục, bài liên quan hoặc menu.", giao_duoc=True)
        # Sitemap, robots
        sm = doc_sitemap()
        if sm is None:
            L.them(None, "sitemap_thieu", "ky_thuat", "cao", "Không đọc được sitemap_index.xml.",
                   "Bật sitemap trong Rank Math.")
        else:
            trong_sm = {chuan_url(u) for u in sm}
            for t in trang:
                if chuan_url(t["url"]) not in trong_sm:
                    L.them(t, "ngoai_sitemap", "ky_thuat", "vua", "Trang không có trong sitemap.",
                           "Kiểm tra Rank Math: loại trang hoặc trang này có bị loại khỏi sitemap.")
            dang_co = {chuan_url(t["url"]) for t in trang}
            la = [u for u in sm if chuan_url(u) not in dang_co
                  and re.search(r"/(tu-van|den-|product|danh-muc)", u)]
            with concurrent.futures.ThreadPoolExecutor(12) as ex:
                for u, (status, _f) in zip(la, ex.map(mo_link, la)):
                    if status != 200:
                        L.them({"loai": "site", "url": u, "id": None, "ten": ""}, "sitemap_loi", "ky_thuat", "cao",
                               "URL trong sitemap trả về HTTP %s." % (status or "không mở được"),
                               "Bỏ URL khỏi sitemap hoặc khôi phục trang.")
        try:
            rb = get(SITE + "/robots.txt", as_json=False)
            if "sitemap:" not in rb.lower():
                L.them(None, "robots_sitemap", "ky_thuat", "thap", "robots.txt chưa khai báo Sitemap.",
                       "Thêm dòng Sitemap: %s/sitemap_index.xml." % SITE)
            for line in rb.splitlines():
                m = re.match(r"\s*disallow:\s*(\S+)", line, re.I)
                if m and m.group(1) not in ("/wp-admin/", "/?s="):
                    bi_chan = [t for t in trang if urllib.parse.urlsplit(t["url"]).path.startswith(m.group(1))]
                    for t in bi_chan[:50]:
                        L.them(t, "robots_chan", "ky_thuat", "cao", "robots.txt chặn trang này (%s)." % line.strip(),
                               "Sửa robots.txt nếu không cố ý.")
        except Exception:
            ghi_chu.append("Không đọc được robots.txt")
    else:
        ghi_chu.append("Quét một phần: không xét trang mồ côi, sitemap, robots.txt")

    # Trung title, trung meta giua cac trang
    for ma, ten, khoa in (("title_trung", "SEO title", "title"), ("meta_trung", "Meta description", "meta")):
        nhom = {}
        for t in trang:
            v = getattr(parsed[t["url"]], khoa) if t["url"] in parsed else None
            if v:
                nhom.setdefault(v.strip().lower(), []).append(t)
        for v, ts in nhom.items():
            if len(ts) > 1:
                for t in ts:
                    khac = [x for x in ts if x is not t]
                    L.them(t, ma, "seo", "vua", "%s trùng với %d trang khác (vd %s)." % (ten, len(khac), khac[0]["url"]),
                           "Viết %s riêng cho từng trang." % ten, giao_duoc=True)

    # So nghia
    if a.khong_embed:
        ghi_chu.append("Bỏ phần so nghĩa (--khong-embed)")
    elif urls_chon:
        ghi_chu.append("Quét một link: không so nghĩa toàn site")
    else:
        print("So nghĩa bằng %s..." % a.model, flush=True)
        loi = kiem_trung_nghia(L, trang, a.model, link_ra)
        if loi:
            ghi_chu.append("Chưa so nghĩa: " + loi)

    # So voi lan truoc
    os.makedirs(OUT, exist_ok=True)
    truoc = sorted(f for f in os.listdir(OUT) if re.fullmatch(r"\d{4}-\d{2}-\d{2}\.json", f))
    ngay = gio_vn().strftime("%Y-%m-%d")
    ra = a.ra or os.path.join(OUT, ngay + ".json")
    cu = {}
    if truoc:  # lan gan nhat (ke ca file hom nay, doc truoc khi ghi de)
        with open(os.path.join(OUT, truoc[-1]), encoding="utf-8") as fh:
            cu = {x["id"]: x for x in json.load(fh).get("loi", []) if x.get("trang_thai_lan") != "da_het"}
    gap = {}
    for x in L.ds:  # bo dong trung id (cung loi o cung trang)
        gap.setdefault(x["id"], x)
    ds = list(gap.values())
    for x in ds:
        x["trang_thai_lan"] = "con" if x["id"] in cu else "moi"
        x["thay_lan_dau"] = cu.get(x["id"], {}).get("thay_lan_dau", ngay)
    pham_vi_url = {chuan_url(t["url"]) for t in trang}
    for k, x in cu.items():
        if k in gap:
            continue
        if toan_site or (x["loai_trang"] in loai_can and not urls_chon) or chuan_url(x["url"]) in pham_vi_url:
            ds.append({**x, "trang_thai_lan": "da_het", "het_ngay": ngay})
        else:
            ds.append(x)  # ngoai pham vi lan nay: giu nguyen
    ds.sort(key=lambda x: (x["trang_thai_lan"] == "da_het", MUC_SO[x["muc"]], x["mang"], x["url"], x["ma"]))
    con = [x for x in ds if x["trang_thai_lan"] != "da_het"]
    tom = {
        "ngay": gio_vn().isoformat(timespec="seconds"), "pham_vi": " ".join(a.pham_vi) or "toan_site",
        "so_trang": {k: sum(t["loai"] == k for t in trang) for k in ("blog", "danh_muc", "san_pham")},
        "so_loi": {m: sum(x["muc"] == m for x in con) for m in ("cao", "vua", "thap")},
        "moi": sum(x["trang_thai_lan"] == "moi" for x in ds), "da_het": sum(x["trang_thai_lan"] == "da_het" for x in ds),
        "theo_mang": {m: sum(x["mang"] == m for x in con) for m in ("noi_dung", "seo", "ky_thuat")},
        "model": None if a.khong_embed else a.model, "nguong": {"trung_nghia": TRUNG_NGHIA, "goi_y_link": GOI_Y_LINK},
        "ghi_chu": ghi_chu, "giay": round(time.time() - bat_dau),
    }
    with open(ra, "w", encoding="utf-8") as fh:
        json.dump({"tom_tat": tom, "loi": ds}, fh, ensure_ascii=False, indent=1)
    print("\nXONG trong %ds. Ghi %s" % (tom["giay"], os.path.relpath(ra, ROOT)))
    print("Lỗi còn: cao %(cao)d, vừa %(vua)d, thấp %(thap)d" % tom["so_loi"],
          "| mới %d, đã hết %d" % (tom["moi"], tom["da_het"]))
    print("Theo mảng: nội dung %(noi_dung)d, SEO %(seo)d, kỹ thuật %(ky_thuat)d" % tom["theo_mang"])
    dem = {}
    for x in con:
        dem[x["ma"]] = dem.get(x["ma"], 0) + 1
    print("Theo loại lỗi:", ", ".join("%s %d" % kv for kv in sorted(dem.items(), key=lambda kv: -kv[1])))
    for g in ghi_chu:
        print("Ghi chú:", g)


if __name__ == "__main__":
    main()

"""Lay anh that tu video (YouTube truoc, roi TikTok, Facebook, Instagram) cho cac cho [ANH] khong gian chung,
canh lap dat, den dang hoat dong. Nguoi dung chot 30/11/2026: nguon video thay cho kho anh (Unsplash, Pixabay),
chu thich ghi nguon anh (kenh, link video).

Cach dung:
  python tools/anh_video.py tim "<tu khoa>" [--nen youtube|tiktok|facebook|instagram] [--so 10]
        # YouTube: tim video CC Full HD truoc, roi video Full HD thuong; loai video co dau hieu AI.
        # TikTok, Facebook, Instagram: tim qua Google (SerpApi, SERPAPI_KEY), chi noi dung cong khai.
  python tools/anh_video.py khung <url | file video> --bai <file_bai.md> [--tu 0:30 --den 3:00] [--so 24]
        # tai doan video (toi da 1080p, chi hinh), cat khung, bo khung mo, toi, trung nhau, trung thumbnail,
        # bo 5% dau va cuoi video; xuat bang-xem.jpg (luoi khung co so va moc thoi gian) va khung.json
  python tools/anh_video.py kiem-google <file_anh.jpg> [--wp | --url <link anh cong khai>] [--video <id>]
        # so voi thumbnail video va moi anh trong anh/*/ (khong dung lai mot khung cho bai khac);
        # --wp: tai tam len Media WordPress (ten kiem-lens-<ma>.jpg), chay Google Lens, xoa han media tam ngay;
        # --url: Google Lens tren link co san. Google da co anh nay o trang khac thi bao LOAI

Khung luu o anh/<ten bai>/_goc/video-<id>/ (tao_anh.py kiem tu xoa _goc/ khi du anh).
Sau khi chon khung: tao_anh.py chuan-hoa <khung> anh/<bai>/<ten>.jpg [--vung x,y,rong,cao],
roi tao_anh.py ghi ... --nguon video --url-nguon <link co moc thoi gian> --kenh "<ten kenh>" --nen youtube.
Khong dung cookie hay tai khoan dang nhap cua nguoi dung.
"""
import argparse
import glob
import json
import os
import re
import subprocess
import sys
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Bo loc tim kiem YouTube (tham so sp): Full HD + Creative Commons, Full HD
SP_CC_HD, SP_HD = "EgQgATAB", "EgIgAQ%3D%3D"
DAU_HIEU_AI = re.compile(r"\bAI[- ]?(generated|video|art|animation|render)|\bsora\b|\bveo ?\d?\b|\bkling\b|\brunway\b|"
                         r"midjourney|stable diffusion|\bpika\b|\bhailuo\b|text[- ]to[- ]video|"
                         r"\b3d (render|animation)|\bcgi\b|tạo bằng ai|video ai\b", re.I)
SITE = {"tiktok": "tiktok.com", "facebook": "facebook.com", "instagram": "instagram.com"}
TEN_NEN = {"youtube": "YouTube", "tiktok": "TikTok", "facebook": "Facebook", "instagram": "Instagram"}


def thoi_gian(s):
    """'1:30' | '90' -> 90.0 giay"""
    if s is None:
        return None
    so = [float(x) for x in str(s).split(":")]
    t = 0.0
    for x in so:
        t = t * 60 + x
    return t


def mmss(t):
    t = int(t)
    return "%d:%02d:%02d" % (t // 3600, t // 60 % 60, t % 60) if t >= 3600 else "%d:%02d" % (t // 60, t % 60)


def ffmpeg_dir():
    """yt-dlp chi nhan file ten ffmpeg(.exe); imageio-ffmpeg dat ten kem phien ban nen chep mot ban sang thu muc rieng."""
    import shutil
    import imageio_ffmpeg
    goc = imageio_ffmpeg.get_ffmpeg_exe()
    d = os.path.join(os.path.expanduser("~"), ".cache", "hlb-ffmpeg")
    dich = os.path.join(d, "ffmpeg.exe" if os.name == "nt" else "ffmpeg")
    if not os.path.isfile(dich) or os.path.getsize(dich) != os.path.getsize(goc):
        os.makedirs(d, exist_ok=True)
        shutil.copy2(goc, dich)
    if d not in os.environ.get("PATH", ""):  # tai tung doan (download_ranges) tim ffmpeg theo PATH, khong theo ffmpeg_location
        os.environ["PATH"] = d + os.pathsep + os.environ.get("PATH", "")
    return d


def ytdlp(opts=None):
    import yt_dlp
    o = {"quiet": True, "no_warnings": True, "noprogress": True, "ffmpeg_location": ffmpeg_dir()}
    o.update(opts or {})
    return yt_dlp.YoutubeDL(o)


def loi_ytdlp(e):
    s = str(e)
    if "not a bot" in s or "Sign in" in s:
        return ("YouTube chặn tải (đòi đăng nhập xác nhận không phải bot). Không dùng tài khoản của người dùng. "
                "Đổi sang video khác hoặc nền tảng khác; nếu mọi video đều bị chặn thì ghi vào báo cáo.")
    if "429" in s:
        return "YouTube giới hạn số lượt (HTTP 429). Ngừng gọi YouTube ở lượt này, chuyển nền tảng khác."
    if "format is not available" in s or "Only images" in s:
        return ("Không lấy được luồng video (thiếu trình chạy JavaScript Deno hoặc bị chặn). "
                "Chạy `python -m pip install -U yt-dlp deno` rồi thử lại; vẫn lỗi thì chuyển video khác.")
    return s.replace("ERROR: ", "")[:300]


# ---------- tim ----------

def tim_youtube(tu_khoa, so):
    q = urllib.parse.quote_plus(tu_khoa)
    ds, da_co = [], set()
    for sp, cc in ((SP_CC_HD, True), (SP_HD, False)):
        url = "https://www.youtube.com/results?search_query=%s&sp=%s" % (q, sp)
        try:
            with ytdlp({"extract_flat": "in_playlist", "playlistend": so * 2}) as y:
                r = y.extract_info(url, download=False)
        except Exception as e:
            print("Lỗi tìm YouTube: %s" % loi_ytdlp(e))
            continue
        for e in r.get("entries") or []:
            if not e or e.get("id") in da_co:
                continue
            da_co.add(e["id"])
            ds.append({"id": e["id"], "tieu_de": e.get("title") or "", "kenh": e.get("channel") or e.get("uploader") or "",
                       "thoi_luong": e.get("duration"), "luot_xem": e.get("view_count"), "cc": cc,
                       "url": "https://www.youtube.com/watch?v=%s" % e["id"], "mo_ta": e.get("description") or ""})
    return ds


def tim_serpapi(tu_khoa, nen, so):
    key = os.environ.get("SERPAPI_KEY")
    if not key:
        sys.exit("Thiếu biến môi trường SERPAPI_KEY để tìm video %s" % TEN_NEN[nen])
    q = "site:%s %s" % (SITE[nen], tu_khoa)
    url = "https://serpapi.com/search.json?" + urllib.parse.urlencode({"engine": "google", "q": q, "num": so * 2,
                                                                       "hl": "vi", "api_key": key})
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "HLB-anh/1.0"}), timeout=60) as r:
        data = json.loads(r.read())
    ds = []
    for h in data.get("organic_results", []) + data.get("video_results", []):
        link = h.get("link") or ""
        if SITE[nen] not in link or not re.search(r"/video/|/reel|/watch|/videos/|/p/|fb\.watch", link):
            continue
        ds.append({"id": link, "tieu_de": h.get("title") or "", "kenh": h.get("source") or "", "thoi_luong": None,
                   "luot_xem": None, "cc": False, "url": link, "mo_ta": h.get("snippet") or ""})
    return ds


def tim(args):
    ds = tim_youtube(args.tu_khoa, args.so) if args.nen == "youtube" else tim_serpapi(args.tu_khoa, args.nen, args.so)
    giu, loai = [], []
    for v in ds:
        chu = v["tieu_de"] + " " + v["mo_ta"]
        if DAU_HIEU_AI.search(chu):
            loai.append((v, "dấu hiệu AI/dựng hình: \"%s\"" % DAU_HIEU_AI.search(chu).group(0)))
        elif v["thoi_luong"] and not 20 <= v["thoi_luong"] <= 1800:
            loai.append((v, "thời lượng %s" % mmss(v["thoi_luong"])))
        else:
            giu.append(v)
    if not giu:
        sys.exit("Không thấy video phù hợp cho \"%s\" trên %s. Đổi từ khóa (tối đa 2 lần) hoặc nền tảng khác."
                 % (args.tu_khoa, TEN_NEN[args.nen]))
    for i, v in enumerate(giu[:args.so], 1):
        print("%d. [%s] %s\n   kênh: %s | %s%s\n   %s" % (
            i, "CC" if v["cc"] else ("Full HD" if args.nen == "youtube" else TEN_NEN[args.nen]), v["tieu_de"],
            v["kenh"] or "?", mmss(v["thoi_luong"]) if v["thoi_luong"] else "?",
            " | %s lượt xem" % format(v["luot_xem"], ",") if v["luot_xem"] else "", v["url"]))
    if loai:
        print("\nĐã loại %d video: %s" % (len(loai), "; ".join("%s (%s)" % (v["tieu_de"][:50], l) for v, l in loai[:6])))
    print("\nƯu tiên video CC khi cảnh tương đương. Tiếp theo: khung <url> --bai <file_bai.md> [--tu --den]")


# ---------- khung ----------

def anh_xam(path, rong=480):
    from PIL import Image
    import numpy as np
    img = Image.open(path).convert("L")
    img = img.resize((rong, max(1, round(img.height * rong / img.width))))
    return np.asarray(img, dtype=np.float32)


def do_net(a):
    """Phuong sai Laplacian: cang lon cang net"""
    lap = -4 * a[1:-1, 1:-1] + a[:-2, 1:-1] + a[2:, 1:-1] + a[1:-1, :-2] + a[1:-1, 2:]
    return float(lap.var())


def dhash(path):
    from PIL import Image
    img = Image.open(path).convert("L").resize((9, 8), Image.LANCZOS)
    px = img.tobytes()
    return sum(1 << i for i in range(64) if px[(i // 8) * 9 + i % 8] > px[(i // 8) * 9 + i % 8 + 1])


def khoang_cach(a, b):
    return bin(a ^ b).count("1")


def thu_muc_bai(bai):
    return os.path.join(ROOT, "anh", os.path.splitext(os.path.basename(bai))[0])


def tai_video(url, out_dir, tu, den):
    """Tai doan [tu, den] (giay; None thi tu chon), chi hinh, toi da 1080p. Tra (file, info, tu, den)."""
    import yt_dlp
    with ytdlp({"skip_download": True}) as y:
        info = y.extract_info(url, download=False)
    dur = info.get("duration") or 0
    if dur:
        tu = max(tu if tu is not None else dur * 0.05, dur * 0.05)
        den = min(den if den is not None else min(dur * 0.95, tu + 480), dur * 0.95)
    else:
        tu, den = tu or 0, den or (tu or 0) + 300
    if den - tu < 3:
        sys.exit("Đoạn cắt quá ngắn (%s đến %s)" % (mmss(tu), mmss(den)))
    opts = {"format": "bv*[height<=1080][ext=mp4]/bv*[height<=1080]/b[height<=1080]/b",
            "outtmpl": os.path.join(out_dir, "video.%(ext)s"), "download_ranges": yt_dlp.utils.download_range_func(None, [(tu, den)]),
            "force_keyframes_at_cuts": False, "overwrites": True}
    with ytdlp(opts) as y:
        info = y.extract_info(url, download=True)
    files = [f for f in glob.glob(os.path.join(out_dir, "video.*")) if not f.endswith(".part")]
    if not files:
        sys.exit("Không tải được video")
    return files[0], info, tu, den


def tai_thumbnail(info, out_dir):
    url = info.get("thumbnail")
    if not url or not url.startswith("https://"):
        return None
    path = os.path.join(out_dir, "thumbnail.jpg")
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "HLB-anh/1.0"}), timeout=30) as r:
            data = r.read()
        from PIL import Image
        import io
        Image.open(io.BytesIO(data)).convert("RGB").save(path, "JPEG")
        return path
    except Exception:
        return None


def khung(args):
    import imageio_ffmpeg
    from PIL import Image
    tu, den = thoi_gian(args.tu), thoi_gian(args.den)
    la_file = os.path.isfile(args.nguon)
    if la_file:
        vid = re.sub(r"[^a-z0-9]+", "-", os.path.splitext(os.path.basename(args.nguon))[0].lower()).strip("-")
    else:
        m = re.search(r"(?:v=|youtu\.be/|shorts/|/video/|/reel/|/p/)([\w-]+)", args.nguon)
        vid = (m.group(1) if m else re.sub(r"[^\w-]+", "-", args.nguon)[-20:]).lower()
    out_dir = os.path.join(thu_muc_bai(args.bai), "_goc", "video-" + vid)
    os.makedirs(out_dir, exist_ok=True)
    for f in glob.glob(os.path.join(out_dir, "k_*.jpg")):
        os.remove(f)
    info, thumb = {}, None
    if la_file:
        video, tu, den = args.nguon, tu or 0, den
    else:
        try:
            video, info, tu, den = tai_video(args.nguon, out_dir, tu, den)
        except SystemExit:
            raise
        except Exception as e:
            sys.exit("Không tải được video: %s" % loi_ytdlp(e))
        thumb = tai_thumbnail(info, out_dir)
    # Tai bang download_ranges: file chi chua doan [tu, den], moc thoi gian trong file tinh tu 0
    lech = 0 if la_file else tu
    bat_dau = tu if la_file else 0
    do_dai = (den - tu) if den else None
    if do_dai is None:
        do_dai = 300
    buoc = max(1.0, do_dai / (args.so * 4))
    ff = imageio_ffmpeg.get_ffmpeg_exe()
    cmd = [ff, "-hide_banner", "-loglevel", "error", "-ss", "%.2f" % bat_dau, "-i", video, "-t", "%.2f" % do_dai,
           "-vf", "fps=1/%.3f" % buoc, "-q:v", "2", os.path.join(out_dir, "k_%04d.jpg")]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        sys.exit("ffmpeg lỗi: %s" % r.stderr[-300:])
    files = sorted(glob.glob(os.path.join(out_dir, "k_*.jpg")))
    if not files:
        sys.exit("Không cắt được khung nào")
    h_thumb = dhash(thumb) if thumb else None
    ds = []
    for i, f in enumerate(files):
        a = anh_xam(f)
        w, h = Image.open(f).size
        ds.append({"file": f, "t": lech + bat_dau + i * buoc, "net": do_net(a), "sang": float(a.mean()),
                   "hash": dhash(f), "rong": w, "cao": h})
    trung_vi = sorted(x["net"] for x in ds)[len(ds) // 2]
    giu, bo = [], {"mờ": 0, "tối/cháy sáng": 0, "trùng": 0, "trùng thumbnail": 0, "nhỏ": 0}
    for x in sorted(ds, key=lambda x: -x["net"]):
        if x["rong"] < 800:
            bo["nhỏ"] += 1
        elif x["net"] < 0.4 * trung_vi or x["net"] < 20:
            bo["mờ"] += 1
        elif not 35 <= x["sang"] <= 225:
            bo["tối/cháy sáng"] += 1
        elif h_thumb is not None and khoang_cach(x["hash"], h_thumb) <= 10:
            bo["trùng thumbnail"] += 1
        elif any(khoang_cach(x["hash"], g["hash"]) <= 8 for g in giu):
            bo["trùng"] += 1
        else:
            giu.append(x)
    giu = sorted(giu[:args.so], key=lambda x: x["t"])
    for f in files:
        if f not in {g["file"] for g in giu}:
            os.remove(f)
    if not args.giu_video and not la_file:
        for f in glob.glob(os.path.join(out_dir, "video.*")):
            os.remove(f)
    if not giu:
        sys.exit("Không còn khung đạt (đã bỏ: %s). Chọn đoạn khác hoặc video khác." % bo)
    url_goc = info.get("webpage_url") or ("" if la_file else args.nguon)
    for n, g in enumerate(giu, 1):
        g["so"] = n
        moi = os.path.join(out_dir, "khung-%02d-%s.jpg" % (n, mmss(g["t"]).replace(":", "m")))
        os.replace(g["file"], moi)
        g["file"] = os.path.relpath(moi, ROOT).replace("\\", "/")
        g["url_moc"] = co_moc(url_goc, g["t"]) if url_goc else ""
    bang_xem(giu, os.path.join(out_dir, "bang-xem.jpg"))
    meta = {"nguon": url_goc or args.nguon, "id": vid, "tieu_de": info.get("title"),
            "kenh": info.get("channel") or info.get("uploader"), "giay_phep": info.get("license"),
            "nen": nen_tang(url_goc) if url_goc else "file", "do_phan_giai": "%dx%d" % (giu[0]["rong"], giu[0]["cao"]),
            "thumbnail": os.path.relpath(thumb, ROOT).replace("\\", "/") if thumb else None,
            "khung": [{k: g[k] for k in ("so", "file", "t", "url_moc", "net", "sang", "hash")} for g in giu]}
    with open(os.path.join(out_dir, "khung.json"), "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=2)
    print("Video: %s | kênh: %s | giấy phép: %s | %s" % (meta["tieu_de"] or args.nguon, meta["kenh"] or "?",
                                                         meta["giay_phep"] or "không ghi (bản quyền thường)", meta["do_phan_giai"]))
    print("Đoạn %s đến %s, cắt %d khung, giữ %d, bỏ: %s" % (mmss(tu), mmss(den or tu + do_dai), len(ds), len(giu),
                                                            ", ".join("%s %d" % kv for kv in bo.items() if kv[1])))
    print("Bảng xem: %s (Read để chọn khung)" % os.path.relpath(os.path.join(out_dir, "bang-xem.jpg"), ROOT))
    for g in giu:
        print("  #%d %s %s" % (g["so"], mmss(g["t"]), g["file"]))
    print("Thumbnail: %s" % ("đã loại khung trùng" if thumb else "không lấy được, tự tránh khung giống ảnh bìa video"))


def co_moc(url, t):
    if "youtube.com" in url or "youtu.be" in url:
        return url + ("&" if "?" in url else "?") + "t=%ds" % int(t)
    return url


def nen_tang(url):
    for k, v in (("youtu", "youtube"), ("tiktok", "tiktok"), ("facebook", "facebook"), ("fb.watch", "facebook"),
                 ("instagram", "instagram")):
        if k in url:
            return v
    return "khac"


def bang_xem(giu, out):
    from PIL import Image, ImageDraw, ImageFont
    cot, o_rong = 4, 420
    o_cao = round(o_rong * 9 / 16)
    hang = (len(giu) + cot - 1) // cot
    sheet = Image.new("RGB", (cot * o_rong, hang * (o_cao + 28)), "white")
    try:
        font = ImageFont.truetype("arial.ttf", 18)
    except OSError:
        font = ImageFont.load_default()
    d = ImageDraw.Draw(sheet)
    for i, g in enumerate(giu):
        img = Image.open(os.path.join(ROOT, g["file"]) if not os.path.isabs(g["file"]) else g["file"]).convert("RGB")
        img.thumbnail((o_rong - 6, o_cao))
        x, y = (i % cot) * o_rong, (i // cot) * (o_cao + 28)
        sheet.paste(img, (x + 3, y + 28))
        d.text((x + 6, y + 4), "#%d  %s  %dx%d" % (g["so"], mmss(g["t"]), g["rong"], g["cao"]), fill="black", font=font)
    sheet.save(out, "JPEG", quality=85)


# ---------- kiem-google ----------

def kiem_google(args):
    path = os.path.abspath(args.file)
    if not os.path.isfile(path):
        sys.exit("Không thấy %s" % args.file)
    h = dhash(path)
    loai = []
    # 1. Khong dung lai anh da co trong anh/*/ (ke ca bai nay), tru chinh file nay va thu muc _goc
    for f in glob.glob(os.path.join(ROOT, "anh", "*", "*.jpg")):
        if os.path.abspath(f) == path:
            continue
        try:
            if khoang_cach(h, dhash(f)) <= 6:
                loai.append("giống ảnh đã có: %s" % os.path.relpath(f, ROOT))
        except Exception:
            pass
    # 2. Khong trung thumbnail video (thumbnail da bi Google thu thap)
    thu_muc = os.path.dirname(path)
    while os.path.basename(os.path.dirname(thu_muc)) != "anh" and os.path.dirname(thu_muc) != thu_muc:
        thu_muc = os.path.dirname(thu_muc)  # anh/<bai>/_goc/video-x/khung.jpg -> anh/<bai>
    for t in glob.glob(os.path.join(thu_muc, "_goc", "video-%s" % (args.video or "*"), "thumbnail.jpg")):
        if khoang_cach(h, dhash(t)) <= 10:
            loai.append("giống thumbnail video %s" % os.path.relpath(t, ROOT))
    # 3. Google Lens (can link anh cong khai): --url, hoac --wp tai tam len Media WordPress roi xoa ngay (chot 30/11/2026)
    lens = "chưa kiểm tra Google Lens (không có link ảnh công khai)"
    if args.url:
        lens = google_lens(args.url, loai)
    elif args.wp and not loai:  # da trung anh co san thi khong can tai len
        lens = lens_qua_wordpress(path, loai)
    if loai:
        print("LOẠI: %s" % args.file)
        for x in loai:
            print("- " + x)
        print(lens)
        sys.exit(1)
    print("ĐẠT: %s không trùng ảnh đã có, không trùng thumbnail. %s" % (args.file, lens))


def google_lens(url, loai, bo_qua=()):
    """Tim anh tren Google Lens (SerpApi). Trang trung (tru chinh link anh va cac ten mien bo_qua) them vao loai."""
    key = os.environ.get("SERPAPI_KEY")
    if not key:
        sys.exit("Thiếu biến môi trường SERPAPI_KEY")
    q = urllib.parse.urlencode({"engine": "google_lens", "url": url, "type": "exact_matches", "api_key": key})
    with urllib.request.urlopen(urllib.request.Request("https://serpapi.com/search.json?" + q,
                                                       headers={"User-Agent": "HLB-anh/1.0"}), timeout=90) as r:
        data = json.loads(r.read())
    if data.get("error") and "hasn't returned any results" not in data["error"]:
        return "Google Lens lỗi: %s" % data["error"]
    trung = [x.get("link") or "" for x in data.get("exact_matches", [])]
    trung = [l for l in trung if url not in l and not any(d in l for d in bo_qua)]
    if trung:
        loai.append("Google đã có ảnh này (%d trang): %s" % (len(trung), ", ".join(trung[:3])))
        return "Google Lens: có %d trang trùng" % len(trung)
    return "Google Lens: không thấy trang nào có ảnh này"


def lens_qua_wordpress(path, loai):
    """Tai anh len Media WordPress voi ten tam (khong chiem ten file that, tranh trung slug khi dang that),
    chay Google Lens tren link cong khai, roi xoa han media tam du ket qua the nao."""
    import shutil
    import tempfile
    import uuid
    sys.path.insert(0, os.path.join(ROOT, "tools"))
    import wp_draft
    auth = wp_draft.credentials()
    tmp_dir = tempfile.mkdtemp()
    tam = os.path.join(tmp_dir, "kiem-lens-%s.jpg" % uuid.uuid4().hex[:12])
    shutil.copyfile(path, tam)
    media_id = None
    try:
        media_id, url = wp_draft.upload_media(tam, "", "Ảnh tạm kiểm tra Google Lens, tự xóa", "", auth)
        return google_lens(url, loai, bo_qua=(urllib.parse.urlparse(wp_draft.API).netloc,))
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)
        if media_id:
            try:
                wp_draft.call("DELETE", "/wp/v2/media/%d?force=true" % media_id, auth=auth)
                print("Đã xóa media tạm %d trên WordPress" % media_id)
            except Exception as e:
                print("CẢNH BÁO: chưa xóa được media tạm %d trên WordPress (%s). Báo người dùng xóa trong Media."
                      % (media_id, e))


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(allow_abbrev=False)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("tim"); p.add_argument("tu_khoa")
    p.add_argument("--nen", choices=("youtube", "tiktok", "facebook", "instagram"), default="youtube")
    p.add_argument("--so", type=int, default=10); p.set_defaults(func=tim)
    p = sub.add_parser("khung"); p.add_argument("nguon", help="link video hoac file video tren may")
    p.add_argument("--bai", required=True); p.add_argument("--tu"); p.add_argument("--den")
    p.add_argument("--so", type=int, default=24); p.add_argument("--giu-video", action="store_true")
    p.set_defaults(func=khung)
    p = sub.add_parser("kiem-google"); p.add_argument("file"); p.add_argument("--url"); p.add_argument("--video")
    p.add_argument("--wp", action="store_true", help="tai tam len Media WordPress de chay Google Lens, xoa ngay sau do")
    p.set_defaults(func=kiem_google)
    for _sp in sub.choices.values():  # lenh con khong ke thua allow_abbrev: chan viet tat --pos, --bo...
        _sp.allow_abbrev = False
    args = ap.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()

"""Kiểm và tạo JSON cho trường serp, outline của từ khóa trên Bảng điều phối HLB (người dùng chốt 30/11/2026).

Dùng:
  python dieu_phoi/outline_len_bang.py Bai_<slug>.md|DM_<slug>.md --kiem
      Agent con tự kiểm trước khi trả báo cáo nghiên cứu. In LỖI, CẢNH BÁO; có LỖI thì thoát mã 1.
  python dieu_phoi/outline_len_bang.py Bai_<slug>.md --ra <file.json> [--ket-luan <KẾT LUẬN của Agent con>]
      Trưởng phòng tạo JSON {"serp", "outline"} rồi ghi bằng ArtifactData action "update"
      (collection tu_khoa, doc_id = id từ khóa, file_path = file JSON, kèm if_version). Có LỖI thì không ghi file.

Đọc nghien_cuu/<tên bài>/serp_bao_cao.md và outline_de_xuat.md, chép nguyên văn vào JSON: không qua tay AI
nên outline trên bảng đúng bản Agent con viết. Với kết luận có lập outline (VIET_BLOG, VIET_DANH_MUC,
CHUA_CO_DANH_MUC; mặc định theo tên file), outline phải đủ 9 mục
(bài blog, quy_tac_blog/nghien_cuu.md Bước 2) hoặc 7 mục (danh mục, 6_Agent_Danh_muc_HLB.md Bước 2) và qua các phép kiểm
máy đo được. Các kết luận khác chỉ cần serp_bao_cao.md, outline (nếu có) chép nguyên văn, không kiểm.
"""
import argparse
import json
import pathlib
import re
import sys
import unicodedata

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "tools"))
import duong_dan  # noqa: E402

GOC = pathlib.Path(duong_dan.ROOT)

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

ap = argparse.ArgumentParser(allow_abbrev=False)
ap.add_argument("file", help="Bai_<slug>.md hoặc DM_<slug>.md (file chưa cần có)")
ap.add_argument("--kiem", action="store_true", help="chỉ kiểm, không tạo JSON")
ap.add_argument("--ra", help="đường dẫn file JSON ghi ra")
# Kết luận có lập outline (phải kiểm đủ mục): VIET_BLOG của Agent Blog, VIET_DANH_MUC, CHUA_CO_DANH_MUC của Agent Danh mục
CO_OUTLINE = ["VIET_BLOG", "VIET_DANH_MUC", "CHUA_CO_DANH_MUC"]
ap.add_argument("--ket-luan", default=None, choices=CO_OUTLINE + ["CHUYEN_DANH_MUC", "CAN_XU_LY"],
                help="mặc định VIET_BLOG (Bai_) hoặc VIET_DANH_MUC (DM_)")
a = ap.parse_args()
if not a.kiem and not a.ra:
    sys.exit("Cần --kiem hoặc --ra <file.json>")

p = pathlib.Path(a.file)
la_dm = p.name.startswith("DM_")
kiem_outline = (a.ket_luan or ("VIET_DANH_MUC" if la_dm else "VIET_BLOG")) in CO_OUTLINE
thu_muc = GOC / "nghien_cuu" / p.stem
f_serp = thu_muc / "serp_bao_cao.md"
f_outline = thu_muc / "outline_de_xuat.md"

loi, canh_bao = [], []


def doc(path, bat_buoc):
    if not path.is_file():
        if bat_buoc:
            loi.append("Thiếu file %s" % path.as_posix())
        return ""
    text = unicodedata.normalize("NFC", path.read_text(encoding="utf-8")).strip()
    if bat_buoc and not text:
        loi.append("File %s trống" % path.as_posix())
    return text


def chia_muc(text, so_muc):
    """Tìm tiêu đề mục 1..so_muc theo thứ tự. Tiêu đề mục là dòng sát lề dạng '## 1. ...', '**1. ...**'
    hoặc '1. **...**'. Trả {số: nội dung mục} và danh sách số mục không thấy."""
    lines = text.splitlines()
    vi_tri, can = {}, 1
    mau = re.compile(r"^(?:#{1,3}\s+\**\s*(\d)\.|\*\*\s*(\d)\.|(\d)\.\s+\*\*)")
    for i, line in enumerate(lines):
        if can > so_muc:
            break
        m = mau.match(line)
        if m and int(next(g for g in m.groups() if g)) == can:
            vi_tri[can] = i
            can += 1
    muc = {}
    so = sorted(vi_tri)
    for k, n in enumerate(so):
        het = vi_tri[so[k + 1]] if k + 1 < len(so) else len(lines)
        muc[n] = "\n".join(lines[vi_tri[n]:het])
    return muc, [n for n in range(1, so_muc + 1) if n not in vi_tri]


SO_KY_TU = re.compile(r"\((\d+)\s*ký tự[^)]*\)")


def lay_chuoi(line, nhan):
    """Lấy chữ sau nhãn (H1, SEO title, Meta description): ưu tiên phần trong `...`, bỏ ghi chú (xx ký tự)."""
    sau = line.split(nhan, 1)[1]
    sau = sau.split(":", 1)[1] if ":" in sau else sau
    m = re.search(r"`([^`]+)`", sau)
    if m:
        chu = m.group(1)
    else:
        chu = SO_KY_TU.split(sau)[0] if SO_KY_TU.search(sau) else sau
        chu = chu.replace("**", "").strip().rstrip(".").strip()
    ghi = SO_KY_TU.search(sau)
    return chu.strip(), int(ghi.group(1)) if ghi else None


def kiem_do_dai(muc_text, nhan, tu, den, bat_buoc):
    dong = next((l for l in muc_text.splitlines() if re.search(r"\b%s\b" % re.escape(nhan), l)), None)
    if dong is None:
        if bat_buoc:
            loi.append("Outline không có dòng %s" % nhan)
        return
    chu, ghi = lay_chuoi(dong, nhan)
    n = len(chu)
    if not chu:
        loi.append("%s trống" % nhan)
        return
    if not tu <= n <= den:
        loi.append("%s dài %d ký tự, cần %d-%d: %s" % (nhan, n, tu, den, chu))
    if ghi is not None and ghi != n:
        loi.append("%s ghi %d ký tự nhưng đếm được %d: %s" % (nhan, ghi, n, chu))
    if ghi is None:
        canh_bao.append("%s chưa ghi số ký tự cạnh dòng" % nhan)


# URL đầy đủ hoặc đường dẫn ngắn dạng /tu-van/<slug>/ (outline hay ghi gọn link nội bộ)
URL = re.compile(r"https?://(?:www\.)?denlednhaxuongcaocap\.com(/[^\s)>|`\"']*)?"
                 r"|(?:(?<=^)|(?<=[\s(>\"'`]))(/[a-z0-9][a-z0-9\-/]*/)(?![\w/])", re.M)


def link_noi_bo(muc_text, moc_dung):
    """URL nội bộ (không tính trang Liên hệ) trong phần trước dòng đầu tiên chứa một trong các mốc."""
    phan = []
    for line in muc_text.splitlines()[1:]:
        if any(m in line.lower() for m in moc_dung):
            break
        phan.append(line)
    urls = []
    for m in URL.finditer("\n".join(phan)):
        duong = (m.group(1) or m.group(2) or "/").rstrip(".,;")
        duong = duong if duong.endswith("/") else duong + "/"
        if "lien-he" in duong or duong in urls:
            continue
        urls.append(duong)
    return urls


serp = doc(f_serp, True)
outline = doc(f_outline, kiem_outline)

if serp:
    _, thieu = chia_muc(serp, 5)
    if thieu:
        canh_bao.append("serp_bao_cao.md không thấy tiêu đề mục %s (cần đủ 5 mục SERP)" % ", ".join(map(str, thieu)))

if kiem_outline and outline:
    so_muc = 7 if la_dm else 9
    muc, thieu = chia_muc(outline, so_muc)
    if thieu:
        loi.append("Outline thiếu mục %s (cần đủ %d mục, tiêu đề dạng '**1. ...**' hoặc '## 1. ...')" % (
            ", ".join(map(str, thieu)), so_muc))
    for n, text in muc.items():
        if len(re.sub(r"\s+", " ", text).strip()) < 25:
            loi.append("Mục %d trống" % n)
    if la_dm:
        if 3 in muc:
            kiem_do_dai(muc[3], "SEO title", 55, 65, True)
            kiem_do_dai(muc[3], "Meta description", 150, 155, False)
        if 4 in muc and re.search(r"^\s*(?:[-*]\s+)?\**H1\b", muc[4], re.M):
            loi.append("Khối dưới có H1 (theme đã hiện tên danh mục làm H1)")
        if 7 in muc:
            urls = link_noi_bo(muc[7], ["dự phòng", "từ bài khác", "link ngoài"])
            if not 2 <= len(urls) <= 6:
                loi.append("Mục 7 có %d link nội bộ, cần 2-6 (không tính trang Liên hệ)" % len(urls))
            if p.stem[3:] and any(u.rstrip("/").endswith("/" + p.stem[3:]) for u in urls):
                loi.append("Mục 7 link về chính danh mục này")
    else:
        if 4 in muc:
            kiem_do_dai(muc[4], "H1", 55, 65, True)
            kiem_do_dai(muc[4], "SEO title", 55, 65, True)
        if 7 in muc:
            urls = link_noi_bo(muc[7], ["link ngoài", "từ bài cũ"])
            if not 3 <= len(urls) <= 5:
                loi.append("Mục 7 có %d link nội bộ trong bài mới, cần 3-5 (không tính trang Liên hệ)" % len(urls))
            so_dm = sum(1 for u in urls if not u.startswith("/tu-van/"))
            if not 1 <= so_dm <= 3:
                canh_bao.append("Mục 7 có %d link về trang danh mục (không thuộc /tu-van/), Knowledge 9.3 yêu cầu 1-3" % so_dm)
    if re.search(r"https?://(?:www\.)?haledco\.com", outline):
        loi.append("Outline có link haledco.com")

for c in canh_bao:
    print("CẢNH BÁO: " + c)
for e in loi:
    print("LỖI: " + e)
if loi:
    print("=> %d LỖI. Giao Agent con sửa outline, chưa ghi lên bảng." % len(loi))
    sys.exit(1)
print("=> 0 LỖI, %d cảnh báo." % len(canh_bao))

if a.ra:
    pathlib.Path(a.ra).write_text(json.dumps({"serp": serp, "outline": outline}, ensure_ascii=False), encoding="utf-8")
    print("Đã ghi %s" % a.ra)

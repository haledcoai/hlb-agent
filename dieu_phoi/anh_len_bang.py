"""Đưa ảnh chờ duyệt của một bài lên tab Kiểm duyệt hình ảnh (collection `anh`) của Bảng điều phối HLB, một lần cho cả bài.

Bước 1: python dieu_phoi/anh_len_bang.py Bai_<slug>.md
        In danh sách file JPG cần tải lên trang (Artifact publish, asset: true, file_paths).
        Ảnh dùng lại hoặc ảnh có sẵn trên website không cần tải, trang hiện bằng URL website.
Bước 2: ghi kết quả tải lên vào một file JSON {"<tên file>.jpg": {"url": "...", "asset_id": "..."}}, rồi
        python dieu_phoi/anh_len_bang.py Bai_<slug>.md --tai-san <file.json> --out <thư mục tạm>
        Script ghi mỗi ảnh một file JSON và in mảng `writes` để dán vào ArtifactData batch.
--tren-bang <thư mục>: thư mục ArtifactData list collection `anh` (out_dir) của bảng. Bắt buộc ở bước 2, nên dùng cả
ở bước 1: ảnh đã có dòng trên bảng (người dùng có thể đã duyệt, loại bỏ, ghi chú) bị bỏ qua, không ghi đè.
Chỉ tạo dòng mới (ảnh chưa có trên trang). Ảnh làm lại cập nhật dòng cũ theo quy_trinh/anh.md (cần if_version, ghi_chu_truoc).
"""
import argparse
import datetime
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
import tao_anh  # noqa: E402

ap = argparse.ArgumentParser(allow_abbrev=False)
ap.add_argument("article")
ap.add_argument("--tai-san", help="JSON ket qua tai anh len trang: {ten: {url, asset_id}}")
ap.add_argument("--out", help="thu muc ghi file JSON tung dong")
ap.add_argument("--tren-bang", help="thu muc ArtifactData list collection anh: bo qua anh da co dong tren bang")
a = ap.parse_args()
import duong_dan  # noqa: E402
a.article = duong_dan.tim_bai(a.article)
sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

bai = os.path.splitext(os.path.basename(a.article))[0]
cho = tao_anh.doc_cho_anh(a.article)
thu_tu = {c["ten"]: (i + 1, c["heading"]) for i, c in enumerate(cho)}
m = {x["ten"]: x for x in tao_anh.doc_manifest(a.article)["anh"]}
ds = [m[c["ten"]] for c in cho if c["ten"] in m and m[c["ten"]].get("trang_thai") == "cho_duyet"]
if a.tai_san and not a.tren_bang:
    sys.exit("Thiếu --tren-bang: ArtifactData list collection anh với out_dir trước, để không ghi đè ảnh đã có trên bảng")
if a.tren_bang:
    if not os.path.isdir(a.tren_bang):
        sys.exit("Không thấy thư mục %s" % a.tren_bang)
    goc = os.path.join(a.tren_bang, "anh") if os.path.isdir(os.path.join(a.tren_bang, "anh")) else a.tren_bang
    da_co = {os.path.splitext(f)[0] for f in os.listdir(goc) if f.endswith(".json")}
    bo = [x["ten"] for x in ds if "%s--%s" % (bai, x["ten"]) in da_co]
    if bo:
        print("Bỏ qua %d ảnh đã có dòng trên bảng (ảnh làm lại cập nhật dòng cũ theo quy_trinh/anh.md): %s"
              % (len(bo), ", ".join(bo)), file=sys.stderr)
    ds = [x for x in ds if x["ten"] not in bo]
if not ds:
    sys.exit("Bài không có ảnh chờ duyệt cần đưa lên bảng")


def url_san(x):
    """Anh da co URL cong khai (dung lai, nguon website) thi trang hien bang URL do, khong tai len trang."""
    return x.get("url_da_tai") if x.get("dung_lai_tu") else (x.get("url_website") if x["nguon"] == "website" else None)


if not a.tai_san:
    can_tai = [os.path.join(tao_anh.ROOT, x["file"]) for x in ds if not url_san(x)]
    print(json.dumps(can_tai, ensure_ascii=False))
    print("%d ảnh cần tải lên trang, %d ảnh dùng URL có sẵn." % (len(can_tai), len(ds) - len(can_tai)), file=sys.stderr)
    sys.exit(0)

if not a.out:
    sys.exit("Thiếu --out")
with open(a.tai_san, encoding="utf-8") as f:
    tai_san = json.load(f)
with open(a.article, encoding="utf-8") as f:
    tieu_de = next((l[2:].strip() for l in f.read().splitlines()
                    if l.startswith("# ") and not l.startswith(("# A.", "# B.", "# C."))), bai)
os.makedirs(a.out, exist_ok=True)
luc = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=7))).isoformat(timespec="seconds")
writes, thieu = [], []
from PIL import Image  # noqa: E402

for x in ds:
    if url_san(x):
        url, asset = url_san(x), ""
    elif x["ten"] in tai_san:
        url, asset = tai_san[x["ten"]]["url"], tai_san[x["ten"]].get("asset_id", "")
    else:
        thieu.append(x["ten"])
        continue
    with Image.open(os.path.join(tao_anh.ROOT, x["file"])) as im:
        rong, cao = im.size
    so, muc = thu_tu[x["ten"]]
    doc = {"bai": bai, "tieu_de_bai": tieu_de, "ten": x["ten"], "thu_tu": so, "muc": muc, "alt": x["alt"],
           "chu_thich": x.get("chu_thich", ""), "nguon": x["nguon"], "url": url, "asset_id": asset, "rong": rong, "cao": cao, "vong": 1,
           "trang_thai": "cho_duyet", "ghi_chu": "",
           "ghi_chu_agent": ("Chú thích: %s. " % x["chu_thich"].rstrip(".") if x.get("chu_thich") else "")
           + ("Dùng lại ảnh đã duyệt %s. " % x["dung_lai_tu"] if x.get("dung_lai_tu") else "")
           + x.get("ghi_chu", ""), "cap_nhat": luc}
    p = os.path.abspath(os.path.join(a.out, "%s--%s.json" % (bai, x["ten"])))
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        json.dump(doc, f, ensure_ascii=False)
    writes.append({"op": "set", "collection": "anh", "doc_id": "%s--%s" % (bai, x["ten"]), "file_path": p})
print(json.dumps(writes, ensure_ascii=False))
if thieu:
    sys.exit("Chưa có URL tải lên trang cho: " + ", ".join(thieu))

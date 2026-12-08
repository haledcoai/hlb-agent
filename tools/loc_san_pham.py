"""Loc file du lieu san pham HLB, chi in cac dong lien quan toi tu khoa (nguoi dung chot 30/11/2026).

Agent khong doc ca file CSV nua, chi doc ket qua loc de bot token.

    python tools/loc_san_pham.py "den led nha xuong 150w"
    python tools/loc_san_pham.py "philips 200w" --cot name,price,lm,ip,url
    python tools/loc_san_pham.py "B8 DX" --tat-ca-cot

Cach loc: so cong suat trong tu khoa (150w, 150 w) loc theo cot w; ten hang (Philips, Rang Dong,
Dien Quang, HALEDCO) va ten dong (BUFO, B1..B11, B8 DX) loc theo cot name, brand. Khong co dieu
kien nao thi in tat ca dong va bao. Luon dung file du_lieu_san_pham_HLB_*.csv moi nhat.
"""
import argparse
import csv
import glob
import os
import re
import sys
import unicodedata

GOC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COT_MAC_DINH = ["name", "price", "brand", "bh", "ip", "w", "lm", "ra", "goc", "url"]
HANG = {
    "philips": ["philips"],
    "rang dong": ["rang dong", "rạng đông"],
    "dien quang": ["dien quang", "điện quang"],
    "haledco": ["haledco"],
}


def bo_dau(s):
    s = s.replace("đ", "d").replace("Đ", "D")
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn").lower()


def file_moi_nhat():
    files = glob.glob(os.path.join(GOC, "du_lieu_san_pham_HLB_*.csv"))
    if not files:
        sys.exit("LỖI: không thấy file du_lieu_san_pham_HLB_*.csv")

    def ngay(f):
        m = re.search(r"(\d{2})-(\d{2})-(\d{4})", f)
        return (m.group(3), m.group(2), m.group(1)) if m else ("0", "0", "0")
    return max(files, key=ngay)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tu_khoa")
    ap.add_argument("--cot", help="các cột cần in, cách nhau bằng dấu phẩy")
    ap.add_argument("--tat-ca-cot", action="store_true")
    a = ap.parse_args()

    f = file_moi_nhat()
    with open(f, encoding="utf-8-sig") as fh:
        rows = list(csv.DictReader(fh))
    q = bo_dau(a.tu_khoa)

    dk = []
    # Cong suat: "150w", "150 w", hoac so sau dau gach trong ten model "bufo3-150" (chot 08/12/2026)
    watt = re.findall(r"(\d{2,3})\s*w\b", q) + re.findall(r"-\s*(\d{2,3})\b", q)
    if watt:
        dk.append(lambda r: r.get("w", "").strip() in watt)
    hang = [k for k, v in HANG.items() if any(x in q for x in v)]
    if hang:
        dk.append(lambda r: any(x in bo_dau(r.get("name", "") + " " + r.get("brand", ""))
                                for k in hang for x in HANG[k]))
    # Ten dong: BUFO, BUFO1..4, B1..B11; "B8 DX" tren website ghi la B8-<cong suat>
    dong = re.findall(r"\b(bufo\s*\d?|b\d{1,2})(?=\b|-)", q)
    if dong:
        mau = [re.sub(r"\s+", "", d) for d in dong]
        dk.append(lambda r: any(re.search(r"\b" + m + r"\b", bo_dau(r.get("name", ""))) for m in mau))

    kq = [r for r in rows if all(d(r) for d in dk)]
    cot = list(rows[0].keys()) if a.tat_ca_cot else (a.cot.split(",") if a.cot else COT_MAC_DINH)

    print("Nguồn: %s (%d/%d dòng)" % (os.path.basename(f), len(kq), len(rows)))
    if "chong chay no" in q or "phong no" in q:
        print("CẢNH BÁO: HLB không bán đèn chống cháy nổ, các dòng dưới là đèn nhà xưởng thường. "
              "Thông tin đèn chống cháy nổ tự nghiên cứu nguồn bên ngoài (Knowledge mục 4).")
    if "haledco" in q:
        print("LƯU Ý: CSV chỉ có model HLB (mã riêng, không ghi hãng HALEDCO). Model HALEDCO tra trên "
              "haledco.com, không link, không nhắc website đó trong bài (Knowledge mục 2.2).")
    if not dk:
        print("CẢNH BÁO: từ khóa không có công suất, hãng hay tên dòng để lọc, in tất cả dòng.")
    if not kq:
        print("Không có dòng nào khớp. Thử bớt điều kiện, hoặc mở trang sản phẩm trên website.")
        return
    print("| " + " | ".join(cot) + " |")
    print("|" + "---|" * len(cot))
    for r in kq:
        print("| " + " | ".join((r.get(c) or "").replace("|", "/") for c in cot) + " |")


if __name__ == "__main__":
    main()

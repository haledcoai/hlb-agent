"""Tao file audit.json cho tab Audit tren Bang dieu phoi HLB tu ket qua tools/audit_web.py.

Dung: python dieu_phoi/audit_len_bang.py [.audit/<ngay>.json]   (bo trong: file moi nhat)
Ghi .audit/bang/audit.json ({"tong_hop": {...}, "loi": [...]}, gon). Skill audit-website dang file nay kem trang bang
bang publish_files (as "audit.json", che do patch, giu index.html), khong qua co so du lieu cua bang de khoi chep
hang tram KB qua chat. Viec nguoi dung bam tren tab (Giao viec, Da sua, Bo qua) nam o collection audit_xu_ly/<id loi>,
script khong dung toi, nen dang lai audit khong lam mat thao tac cua nguoi dung.
"""
import json
import pathlib
import re
import sys

GOC = pathlib.Path(__file__).resolve().parent.parent / ".audit"
GIU = ("id", "ma", "url", "url_2", "id_wp", "loai_trang", "ten", "mang", "muc", "mo_ta", "goi_y", "giao_duoc",
       "trang_thai_lan", "thay_lan_dau", "het_ngay", "do_giong")


def main():
    sys.stdout.reconfigure(encoding="utf-8")  # Windows mac dinh cp1252
    if len(sys.argv) > 1:
        f = pathlib.Path(sys.argv[1])
    else:
        ds = sorted(p for p in GOC.glob("*.json") if re.fullmatch(r"\d{4}-\d{2}-\d{2}\.json", p.name))
        if not ds:
            sys.exit("Chưa có kết quả audit. Chạy python tools/audit_web.py trước.")
        f = ds[-1]
    d = json.loads(f.read_text(encoding="utf-8"))
    loi = [{k: x[k] for k in GIU if x.get(k) not in (None, "", False)} for x in d["loi"]]
    ra = GOC / "bang" / "audit.json"
    ra.parent.mkdir(parents=True, exist_ok=True)
    ra.write_text(json.dumps({"tong_hop": {**d["tom_tat"], "file": f.name}, "loi": loi}, ensure_ascii=False,
                             separators=(",", ":")), encoding="utf-8")
    print("Ghi %s (%d lỗi, %d KB). Đăng kèm bảng: publish_files as audit.json." % (ra, len(loi), ra.stat().st_size // 1024))


if __name__ == "__main__":
    main()

"""Tao JSON cho tab Audit tren Bang dieu phoi HLB tu ket qua tools/audit_web.py.

Dung: python dieu_phoi/audit_len_bang.py [.audit/<ngay>.json]   (bo trong: file moi nhat)
In ra mot JSON {"tong_hop": {...}, "phan": [{...}, ...]}. Phien ghi bang db_write (Skill audit-website):
  - audit/tong_hop  = tong_hop (set), co so_phan
  - audit/p1 .. audit/pN = phan[0..N-1] (set); phan cu thua (so_phan lan truoc lon hon) thi delete
Viec nguoi dung bam tren tab (Giao viec, Da sua, Bo qua) nam o collection audit_xu_ly/<id loi>, script khong dung toi,
nen ghi lai audit khong lam mat thao tac cua nguoi dung. Loi da het (lan quet nay khong con) giu de bang hien "Da het".
"""
import json
import pathlib
import re
import sys

GOC = pathlib.Path(__file__).resolve().parent.parent / ".audit"
MOI_PHAN = 120  # loi moi tai lieu, giu moi tai lieu nho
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
    phan = [{"loi": loi[i:i + MOI_PHAN]} for i in range(0, len(loi), MOI_PHAN)]
    json.dump({"tong_hop": {**d["tom_tat"], "file": f.name, "so_phan": len(phan)}, "phan": phan},
              sys.stdout, ensure_ascii=False, separators=(",", ":"))


if __name__ == "__main__":
    main()

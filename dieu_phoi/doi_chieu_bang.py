"""Đối chiếu Bảng điều phối HLB với file bài trên repo, tìm chỗ bảng hiện sai (bản nháp cũ, điểm cũ, bài không có trên bảng).

Dùng (mỗi lượt điều phối, DIEU_PHOI.md mục 4 bước 2, và sau khi một thread sửa bài):
  ArtifactData list collection tu_khoa, bai_viet và da_xoa với out_dir=<thư mục tạm>
  python dieu_phoi/doi_chieu_bang.py <thư mục tạm>

Thư mục tạm là thư mục ArtifactData ghi ra, có tu_khoa/<id>.json, bai_viet/<id>.json, da_xoa/<id>.json.
Từ khóa đang tạm dừng (tam_dung, dang_dung, bo_qua) không bị đối chiếu, bài đã xóa trên bảng (da_xoa) không bị nạp lại.
In từng việc cần làm; không ghi gì lên bảng. Thoát mã 1 khi có chỗ lệch.
"""
import datetime
import glob
import hashlib
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import duong_dan  # noqa: E402
DUNG = ("tam_dung", "dang_dung", "bo_qua")  # tạm dừng từng bài (bo_qua là tên cũ của tam_dung)
# Noi dung danh muc da ghi len website: Trang nhap da vao Thung rac, khong doi chieu nhap nua (DIEU_PHOI muc 3c)
DM_DA_AP_DUNG = ("cho_ap_dung", "dang_ap_dung", "cho_dan_khoi_tren", "cho_kiem_trang", "da_ap_dung")


def doc(path):
    with open(path, encoding="utf-8") as f:
        d = json.load(f)
    return d.get("data", d)


def gio(iso):
    try:
        return datetime.datetime.fromisoformat(str(iso).replace("Z", "+00:00"))
    except ValueError:
        return None


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    if len(sys.argv) != 2 or sys.argv[1].startswith("-"):
        sys.exit(__doc__)
    if not os.path.isdir(sys.argv[1]) or not os.path.isdir(os.path.join(sys.argv[1], "tu_khoa")) and not os.path.isdir(os.path.join(sys.argv[1], "da_xoa")):
        # Thu muc export loi hoac rong: khong bao "moi bai chua co dong tren bang" (de Agent khong nap trung)
        sys.exit("Không thấy dữ liệu bảng trong %s (cần thư mục tu_khoa/ hoặc da_xoa/ từ ArtifactData list). Kiểm tra lại out_dir." % sys.argv[1])
    goc = sys.argv[1]
    rows = {os.path.splitext(os.path.basename(p))[0]: doc(p) for p in glob.glob(os.path.join(goc, "tu_khoa", "*.json"))}
    bai_viet = {os.path.splitext(os.path.basename(p))[0]: doc(p) for p in glob.glob(os.path.join(goc, "bai_viet", "*.json"))}
    da_xoa = {os.path.splitext(os.path.basename(p))[0]: doc(p) for p in glob.glob(os.path.join(goc, "da_xoa", "*.json"))}
    lech = 0
    co_tren_bang = {x.get("file_bai") for x in da_xoa.values() if x.get("file_bai")}
    bay_gio = datetime.datetime.now(datetime.timezone.utc)
    for rid, r in sorted(rows.items()):
        fb = r.get("file_bai")
        if fb:
            co_tren_bang.add(fb)
        if r.get("trang_thai") == "dang_dung":
            t = gio(r.get("khoa_luc") or r.get("cap_nhat"))
            if t and t.tzinfo and bay_gio - t > datetime.timedelta(hours=1):
                lech += 1
                print("- %s: dang_dung quá 1 giờ, Agent không xác nhận dừng: chuyển tam_dung, truoc_khi_dung là trạng thái chờ"
                      " tương ứng (DIEU_PHOI mục 3b)" % rid)
            continue
        if r.get("trang_thai", "").startswith("dang_"):
            t = gio(r.get("khoa_luc") or r.get("cap_nhat"))
            if t and t.tzinfo and bay_gio - t > datetime.timedelta(hours=1):
                lech += 1
                print("- %s: %s có khoa_luc quá 1 giờ, lượt trước bị ngắt: đưa về trạng thái chờ tương ứng, ghi lịch sử "
                      "\"Lượt trước bị ngắt, làm tiếp từ <tien_do>\" (DIEU_PHOI mục 4 bước 2)" % (rid, r["trang_thai"]))
        if not fb or r.get("trang_thai") in DUNG:
            continue
        path = duong_dan.tim_bai(os.path.join(ROOT, fb))
        viec = []
        if not os.path.isfile(path):
            viec.append("không thấy file %s trên repo" % fb)
        else:
            with open(path, "rb") as f:
                sha = hashlib.sha256(f.read()).hexdigest()
            try:
                phieu = doc(os.path.join(ROOT, ".danh_gia", os.path.splitext(fb)[0] + ".json"))
            except OSError:
                phieu = {}
            khop = phieu.get("sha256") == sha
            if not khop:
                viec.append("file bài sửa sau lần chấm cuối: chấm lại (vòng duyệt CLAUDE.md)")
            dv = r.get("diem_vong") or []
            if khop and (not dv or dv[-1].get("diem") != phieu.get("diem_tinh") or dv[-1].get("vong") != phieu.get("vong")):
                viec.append("diem_vong trên bảng (%s) khác phiếu mới nhất (vòng %s, %s điểm): thêm vòng mới, cập nhật bao_cao"
                            % (dv[-1] if dv else "trống", phieu.get("vong"), phieu.get("diem_tinh")))
            dm = fb.startswith("DM_")
            lenh_nhap = "danh_muc.py nhap --post" if dm else "wp_draft.py --post --draft-id"
            if dm and r.get("trang_thai") in DM_DA_AP_DUNG:
                try:
                    ap = doc(os.path.join(ROOT, "danh_muc", os.path.splitext(fb)[0] + ".json")).get("ap_dung") or {}
                except OSError:
                    ap = {}
                if r.get("trang_thai") == "da_ap_dung" and ap.get("sha") and ap["sha"] != sha:
                    viec.append("file sửa sau khi đã ghi lên danh mục: chấm lại, tạo Trang nháp mới, chờ người dùng duyệt áp dụng lại")
                nk = None
            else:
                nk = r.get("nhap_khop")
            if nk:
                if nk.get("sha"):
                    nhap_cu = nk["sha"] != sha
                else:  # nhap_khop cu chua ghi sha: so gio day nhap voi gio cham cuoi
                    # phieu cu ghi gio may khong mui gio (Windows: gio VN, cloud: UTC). Coi la UTC: neu sai thi
                    # phieu hien muon hon 7 gio, chi lam bao "nhap cu" thua (an toan), khong bo sot.
                    tg = phieu.get("thoi_gian", "")
                    t_nk, t_ph = gio(nk.get("luc")), gio(tg if re.search(r"[+-]\d\d:\d\d$|Z$", tg) else tg + "+00:00")
                    nhap_cu = bool(t_nk and t_ph and t_ph > t_nk)
                if nhap_cu:
                    viec.append("bản nháp WP %s là bản cũ nhưng bảng ghi đã cập nhật: xóa nhap_khop, đẩy lại nháp (%s) khi phiếu ĐẠT"
                                % (r.get("draft_id"), lenh_nhap))
            elif r.get("draft_id") and khop and phieu.get("ket_luan") == "DAT" and not (dm and r.get("trang_thai") in DM_DA_AP_DUNG):
                viec.append("phiếu ĐẠT nhưng bản nháp %s chưa cập nhật: đẩy lại nháp bằng %s (DIEU_PHOI mục 3a)"
                            % (r.get("draft_id"), lenh_nhap))
            bv = bai_viet.get(rid)
            if bv and bv.get("sha") != sha and khop:
                viec.append("bài trên bảng (bai_viet) là bản cũ: chạy bai_len_bang.py rồi set bai_viet/%s" % rid)
            elif not bv and khop:
                viec.append("chưa có bai_viet/%s: chạy bai_len_bang.py rồi set" % rid)
        if viec:
            lech += 1
            print("- %s (%s, %s):" % (rid, fb, r.get("trang_thai")))
            for v in viec:
                print("    * " + v)
    for xid, x in sorted(da_xoa.items()):
        if x.get("trang_thai") != "cho_xu_ly":
            continue
        lech += 1
        viec = []
        if x.get("anh"):
            viec.append("xóa %d tài sản ảnh trên bảng (Artifact delete, path là asset_id)" % len([a for a in x["anh"] if a.get("asset_id")]))
        if x.get("xoa_nhap") and x.get("draft_id"):
            loai = "pages" if str(x.get("file_bai", "")).startswith("DM_") else "posts"
            viec.append("chuyển %s WP %s vào Thùng rác: DELETE /wp-json/wp/v2/%s/%s không force"
                        % ("Trang nháp" if loai == "pages" else "bản nháp", x["draft_id"], loai, x["draft_id"]))
        print("- da_xoa/%s (%s): %s; xong thì trang_thai da_xu_ly (DIEU_PHOI mục 3b)"
              % (xid, x.get("tu_khoa"), ", ".join(viec) or "không còn việc"))
    for path in duong_dan.tat_ca_bai():
        if os.path.basename(path) not in co_tren_bang:
            lech += 1
            print("- %s: có trên repo, không có dòng tu_khoa trên bảng. Nạp lên bảng (DIEU_PHOI mục 2) để duyệt và theo dõi"
                  % os.path.basename(path))
    print("Bảng khớp repo." if not lech else "%d bài cần cập nhật bảng." % lech)
    sys.exit(1 if lech else 0)


if __name__ == "__main__":
    main()

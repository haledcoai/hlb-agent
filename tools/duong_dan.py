"""Thu muc chua file bai (nguoi dung chot 30/11/2026).

- Bai blog Bai_<slug>.md nam trong bai_viet/
- Noi dung danh muc DM_<slug>.md nam trong danh_muc/ (cung cho voi DM_<slug>.json trang thai Trang nhap)

Cac script nhan ca duong dan day du (bai_viet/Bai_x.md) lan ten tran (Bai_x.md): tim_bai() doi ten tran ve dung thu muc.
Bang dieu phoi van ghi file_bai la ten tran.
"""
import glob
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
THU_MUC_BAI = {"Bai_": "bai_viet", "DM_": "danh_muc"}


def thu_muc_cua(ten):
    """Thu muc (duong dan tuyet doi) chua file bai ten Bai_*/DM_*; None neu ten khong phai file bai."""
    ten = os.path.basename(ten)
    for tien_to, thu_muc in THU_MUC_BAI.items():
        if ten.startswith(tien_to):
            return os.path.join(ROOT, thu_muc)
    return None


def tim_bai(duong_dan):
    """Duong dan that cua file bai. Giu nguyen neu file ton tai hoac da ghi kem thu muc;
    ten tran Bai_x.md / DM_x.md (hoac duong dan cu o goc repo) doi ve bai_viet/, danh_muc/."""
    if not duong_dan or os.path.isfile(duong_dan):
        return duong_dan
    thu_muc = thu_muc_cua(duong_dan)
    if not thu_muc:
        return duong_dan
    cha = os.path.dirname(os.path.abspath(duong_dan))
    if os.path.normcase(cha) not in (os.path.normcase(ROOT), os.path.normcase(os.getcwd())):
        return duong_dan  # nguoi dung ghi ro thu muc khac: de script bao khong thay file
    return os.path.join(thu_muc, os.path.basename(duong_dan))


def tat_ca_bai():
    """Moi file bai tren repo (bai blog va noi dung danh muc)."""
    return sorted(glob.glob(os.path.join(ROOT, "bai_viet", "Bai_*.md"))
                  + glob.glob(os.path.join(ROOT, "danh_muc", "DM_*.md")))

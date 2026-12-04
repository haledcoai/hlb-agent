"""Ghep/xu ly anh that cho bai den-chong-chay-no-0-6m. Chay tu thu muc goc repo, can OpenCV, Pillow."""
import sys, re
sys.path.insert(0, "tools")
import cv2, numpy as np
from PIL import Image
D = "anh/Bai_den-chong-chay-no-0-6m/"
G = D + "_goc/"

def sach_hasoco():
    # Xoa chu HASOCO do (inpaint) khoi anh trang hang Hasoco
    im = cv2.imread(G + "hasoco.jpg")
    hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
    m = (((hsv[..., 0] < 10) | (hsv[..., 0] > 170)) & (hsv[..., 1] > 120) & (hsv[..., 2] > 120)).astype(np.uint8) * 255
    m = cv2.dilate(m, np.ones((7, 7), np.uint8), iterations=2)
    cv2.imwrite(G + "hasoco_sach.jpg", cv2.inpaint(im, m, 5, cv2.INPAINT_TELEA))

def dat_nen_trang(src, dst, w=820, h=None):
    im = Image.open(src).convert("RGB")
    h = h or max(im.height, 400)
    if im.width > w or im.height > h:
        im.thumbnail((w, h))
    c = Image.new("RGB", (w, h), "white")
    c.paste(im, ((w - im.width) // 2, (h - im.height) // 2))
    c.save(dst, quality=92)

if __name__ == "__main__":
    sach_hasoco()
    dat_nen_trang(G + "haledco.jpg", G + "p_haledco.jpg", h=600)
    dat_nen_trang(G + "hasoco_sach.jpg", G + "p_hasoco.jpg", h=563)
    dat_nen_trang(G + "hal_cautao.webp", G + "p_cautao.jpg", h=450)
    from mau_anh import luoi_san_pham
    from mau_anh import luu
    luu(luoi_san_pham([G + "haledco.jpg", G + "banmai.webp", G + "hasoco_sach.jpg"], so_cot=3), D, "anh-ghep-ba-bo-den-chong-no-dai-0-6m-haledco-ban-mai-hasoco.jpg")
    luu(luoi_san_pham([G + "haledco.jpg", G + "hal_doi.jpg"], so_cot=2), D, "mang-den-chong-no-0-6m-don-mot-tuyp-doi-hai-tuyp.jpg")

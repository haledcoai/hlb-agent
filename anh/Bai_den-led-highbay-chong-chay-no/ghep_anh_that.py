"""Đặt ảnh sản phẩm trang hãng (600-1100 px) lên khung 820x520 nền trắng, không đổi hình.
Chạy: python anh/Bai_den-led-highbay-chong-chay-no/ghep_anh_that.py  (đọc _goc/, ghi _tam/ rồi chuan-hoa)."""
import os
from PIL import Image, ImageChops

D = os.path.dirname(os.path.abspath(__file__))
G = os.path.join(D, "_goc")
T = os.path.join(D, "_tam")
os.makedirs(T, exist_ok=True)

# tên đầu ra: (ảnh gốc, màu nền)
DS = {
    "haledco-hlep1-50w-den-highbay-chong-no-mat-truoc": "haledco-hlep1-50w.jpg",
    "potech-ohbf8231-50-den-highbay-chong-no": "potech50c.jpg",
    "haledco-hlep1-100w-den-highbay-chong-no-mat-truoc": "haledco-hlep1-100w.jpg",
    "benwei-ex-100w-den-highbay-chong-no": "benwei-a907.jpg",
    "haledco-hlep1-150w-den-highbay-chong-no-mat-truoc": "haledco-hlep1-150w.jpg",
    "athaco-atcn150w-den-highbay-chong-no-mat-truoc": "ath--led-highbay.jpg",
    "haledco-hlep2-200-den-highbay-chong-no-mat-truoc": "haledco-hlep2-200.jpg",
    "potech-ohbf8119-240-den-highbay-chong-no-mat-truoc": "potech240.jpg",
}

W, H, CAO_SP = 820, 520, 470
for ten, goc in DS.items():
    im = Image.open(os.path.join(G, goc)).convert("RGB")
    nen = Image.new("RGB", im.size, (255, 255, 255))
    diff = ImageChops.difference(im, nen).convert("L").point(lambda p: 255 if p > 18 else 0)
    box = diff.getbbox()
    if box:
        im = im.crop(box)
    ty = min(CAO_SP / im.height, (W - 80) / im.width, 1.0)
    im = im.resize((round(im.width * ty), round(im.height * ty)), Image.LANCZOS)
    canvas = Image.new("RGB", (W, H), (255, 255, 255))
    canvas.paste(im, ((W - im.width) // 2, (H - im.height) // 2))
    canvas.save(os.path.join(T, ten + ".jpg"), quality=92)
    print(ten, im.size)

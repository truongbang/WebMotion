"""Tạo bản đồ độ phồng (depth) từ ảnh đã tách nền, để web "thổi phồng" ảnh phẳng thành khối 3D.

Ý tưởng: điểm càng xa mép vật thể thì càng phồng cao (distance transform), uốn theo cung tròn
cho mép bo tròn như ổ bánh. Ảnh ra là PNG xám: trắng = phồng nhất, đen = mép/ngoài vật thể.

Cách dùng:
    python tao-do-sau.py <thu-muc-anh-webp> [<rong-toi-da>=384]
Kết quả: <thu-muc>/_depth/<ten>.png
"""
import glob
import os
import sys

import cv2
import numpy as np
from PIL import Image


def depth_of(path, max_w):
    im = Image.open(path).convert("RGBA")
    if im.width > max_w:
        im = im.resize((max_w, round(im.height * max_w / im.width)), Image.LANCZOS)
    a = np.asarray(im.getchannel("A"))
    # lấy vùng gần như đặc rồi co vào 2px: sườn dốc của khối nằm trọn trong vùng ảnh đặc,
    # nếu không sườn sẽ rơi vào viền mờ, bị cắt khi vẽ và lộ khe đen lúc xoay nghiêng
    mask = (a > 200).astype(np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    mask = cv2.erode(mask, np.ones((3, 3), np.uint8), iterations=2)
    dist = cv2.distanceTransform(mask, cv2.DIST_L2, 5)
    if dist.max() <= 0:
        raise SystemExit(f"Ảnh không có vật thể: {path}")
    d = dist / dist.max()
    d = np.sqrt(np.clip(1 - (1 - d) ** 2, 0, 1))           # mặt cắt cung tròn: mép bo, giữa phẳng dần
    d = cv2.GaussianBlur(d.astype(np.float32), (0, 0), 1.6) * mask
    return Image.fromarray((d * 255).astype(np.uint8), "L")


def main():
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    src = sys.argv[1]
    max_w = int(sys.argv[2]) if len(sys.argv) > 2 else 384
    out = os.path.join(src, "_depth")
    os.makedirs(out, exist_ok=True)
    for p in sorted(glob.glob(os.path.join(src, "*.webp"))):
        name = os.path.splitext(os.path.basename(p))[0]
        img = depth_of(p, max_w)
        img.save(os.path.join(out, name + ".png"), optimize=True)
        print(name, img.size)


if __name__ == "__main__":
    main()

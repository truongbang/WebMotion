"""Thu nhỏ khung PNG thô (dựng gấp đôi để khử răng cưa) và nén WebP cho trang.

  python ma-hoa.py <thư mục PNG thô> <thư mục WebP ra> <rộng> <cao> [chất lượng]
  python ma-hoa.py still <thư mục PNG thô ảnh tĩnh> <thư mục ra> [chất lượng]
"""
import glob
import os
import sys
from PIL import Image


def encode(src, dst, size=None, q=72):
    im = Image.open(src).convert("RGB")
    if size:
        im = im.resize(size, Image.LANCZOS)
    else:
        im = im.resize((im.width // 2, im.height // 2), Image.LANCZOS)
    im.save(dst, "WEBP", quality=q, method=6)
    return os.path.getsize(dst)


if sys.argv[1] == "still":
    src_dir, out_dir = sys.argv[2], sys.argv[3]
    q = int(sys.argv[4]) if len(sys.argv) > 4 else 80
    os.makedirs(out_dir, exist_ok=True)
    for f in sorted(glob.glob(os.path.join(src_dir, "*.png"))):
        n = encode(f, os.path.join(out_dir, os.path.splitext(os.path.basename(f))[0] + ".webp"), None, q)
        print(os.path.basename(f), round(n / 1024), "KB")
else:
    src_dir, out_dir, w, h = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    q = int(sys.argv[5]) if len(sys.argv) > 5 else 72
    os.makedirs(out_dir, exist_ok=True)
    total = 0
    files = sorted(glob.glob(os.path.join(src_dir, "*.png")))
    for f in files:
        total += encode(f, os.path.join(out_dir, os.path.splitext(os.path.basename(f))[0] + ".webp"), (w, h), q)
    print(f"{len(files)} khung, tong {total / 1024 / 1024:.2f} MB, trung binh {total / max(1, len(files)) / 1024:.0f} KB")

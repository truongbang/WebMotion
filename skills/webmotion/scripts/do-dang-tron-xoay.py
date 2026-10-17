"""Đo dáng vật thể tròn xoay (lon, chai, cốc) từ ảnh chính diện đã tách nền, để dựng khối 3D bằng LatheGeometry.

Với mỗi hàng ảnh: lấy nửa bề rộng vùng vật thể. Kết quả JSON:
  {"aspect": cao/rộng của ảnh, "profile": [[v, r], ...]}
  v: 0 ở đáy, 1 ở đỉnh; r: nửa bề rộng, tính theo bề rộng ảnh (0..0.5).

Cách dùng:
    python do-dang-tron-xoay.py <anh-tach-nen.webp> [<so-diem>=90]
Ghi ra cùng tên, đuôi .json
"""
import json
import os
import sys

import numpy as np
from PIL import Image


def main():
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    src = sys.argv[1]
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 90
    im = Image.open(src).convert("RGBA")
    a = np.asarray(im.getchannel("A")) > 128
    rows = np.where(a.any(axis=1))[0]
    top, bot = rows.min(), rows.max()
    prof = []
    for k in range(n + 1):
        y = round(bot - (bot - top) * k / n)           # từ đáy lên đỉnh
        xs = np.where(a[y])[0]
        if xs.size == 0:
            continue
        half = (xs.max() - xs.min() + 1) / 2 / im.width
        prof.append([round(1 - y / (im.height - 1), 4), round(half, 4)])
    out = os.path.splitext(src)[0] + ".json"
    json.dump({"aspect": round(im.height / im.width, 4), "profile": prof}, open(out, "w"))
    print(out, len(prof), "điểm, r lớn nhất", max(p[1] for p in prof))


if __name__ == "__main__":
    main()

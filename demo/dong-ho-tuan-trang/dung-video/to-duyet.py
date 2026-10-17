"""Ghép các ảnh soát thành một tờ duyệt: python to-duyet.py <thư mục> <mẫu tên> <ảnh ra> [số cột]"""
import sys, glob, os
from PIL import Image, ImageDraw
d, pat, outp = sys.argv[1], sys.argv[2], sys.argv[3]
cols = int(sys.argv[4]) if len(sys.argv) > 4 else 4
fs = sorted(glob.glob(os.path.join(d, pat)))
ims = [Image.open(f).convert("RGB") for f in fs]
w, h = ims[0].size
sc = 480 / w
tw, th = int(w * sc), int(h * sc)
rows = (len(ims) + cols - 1) // cols
sheet = Image.new("RGB", (cols * tw, rows * (th + 18)), "#222")
dr = ImageDraw.Draw(sheet)
for i, (im, f) in enumerate(zip(ims, fs)):
    x, y = (i % cols) * tw, (i // cols) * (th + 18)
    sheet.paste(im.resize((tw, th)), (x, y + 18))
    dr.text((x + 4, y + 3), os.path.basename(f), fill="#ddd")
sheet.save(outp, quality=88)
print(outp, sheet.size)

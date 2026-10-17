"""Tách nền ảnh sản phẩm bằng rembg (mô hình u2net có sẵn trên máy), cắt sát vật thể, xuất WebP trong suốt.

Cách dùng:
    python tach-nen.py <thu-muc-ra> <anh-vao-1>=<ten-ra-1>[:phang] [...]
Thêm hậu tố ":phang" cho vật thể rời rạc nhiều cụm (rau, hạt, giọt nước): tách theo màu nền phẳng
thay vì rembg, vì rembg chỉ giữ cụm lớn nhất.
Ví dụ:
    python tach-nen.py assets assets/_goc/img-1.png=01_vo-tren assets/_goc/img-2.png=02_rau

Mỗi ảnh ra kèm dòng JSON: tên, kích thước sau cắt, khung vật thể trong ảnh gốc (để xếp các lớp đúng vị trí).
"""
import json
import os
import sys

import numpy as np
from PIL import Image, ImageFilter
from rembg import new_session, remove

PAD = 24          # chừa lề quanh vật thể sau khi cắt (px)
MAX_W = 1600      # giới hạn chiều rộng để web nhẹ


def tach_nen_phang(im):
    """Alpha theo khoảng cách màu tới màu nền (lấy trung vị viền ảnh). Dùng khi nền một màu."""
    arr = np.asarray(im.convert("RGB")).astype(np.float32)
    vien = np.concatenate([arr[:8].reshape(-1, 3), arr[-8:].reshape(-1, 3),
                           arr[:, :8].reshape(-1, 3), arr[:, -8:].reshape(-1, 3)])
    nen = np.median(vien, axis=0)
    d = np.sqrt(((arr - nen) ** 2).sum(axis=2))
    alpha = np.clip((d - 14) / 26, 0, 1) * 255
    out = im.convert("RGBA")
    out.putalpha(Image.fromarray(alpha.astype(np.uint8)))
    return out


def loang_mau(im):
    """Loang màu vật thể ra vùng trong suốt quanh mép. Không loang thì điểm ảnh trong suốt mang màu đen,
    khi trình duyệt phóng/thu ảnh sẽ lem thành viền đen quanh vật thể (rất rõ khi xoay 3D)."""
    import cv2
    arr = np.asarray(im.convert("RGBA")).astype(np.float32)
    rgb, a = arr[..., :3], arr[..., 3:] / 255
    out = rgb.copy()
    known = a[..., 0] > .6
    acc_c, acc_w = rgb * a, a
    for k in (3, 9, 27, 81):                    # nhiều cỡ để lấp cả vùng xa mép
        c = cv2.blur(acc_c, (k, k)); w = cv2.blur(acc_w, (k, k))[..., None] if acc_w.ndim == 3 else cv2.blur(acc_w, (k, k))
        w = w if w.ndim == 3 else w[..., None]
        fill = c / np.maximum(w, 1e-4)
        hole = ~known & (w[..., 0] > 1e-3)
        out[hole] = fill[hole]
        known = known | hole
    res = np.dstack([np.clip(out, 0, 255), arr[..., 3]]).astype(np.uint8)
    return Image.fromarray(res, "RGBA")


def tach(session, src, out_dir, name, phang=False):
    im = Image.open(src).convert("RGBA")
    cut = tach_nen_phang(im) if phang else remove(im, session=session, post_process_mask=True)
    # làm mềm mép một chút để không bị răng cưa khi đặt lên nền tối
    a = cut.getchannel("A").filter(ImageFilter.GaussianBlur(0.6))
    cut.putalpha(a)
    box = a.point(lambda v: 255 if v > 12 else 0).getbbox()
    if not box:
        raise SystemExit(f"Không tìm thấy vật thể trong {src}")
    l, t, r, b = box
    l, t = max(0, l - PAD), max(0, t - PAD)
    r, b = min(im.width, r + PAD), min(im.height, b + PAD)
    cut = cut.crop((l, t, r, b))
    if cut.width > MAX_W:
        cut = cut.resize((MAX_W, round(cut.height * MAX_W / cut.width)), Image.LANCZOS)
    cut = loang_mau(cut)
    path = os.path.join(out_dir, name + ".webp")
    cut.save(path, "WEBP", quality=88, method=6, exact=True)   # exact: giữ màu ở vùng trong suốt
    return {"name": name, "file": os.path.basename(path), "w": cut.width, "h": cut.height,
            "src_w": im.width, "src_h": im.height, "box": [l, t, r, b]}


def main():
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    if sys.argv[1] == "--loang":
        # xử lý lại các ảnh đã tách nền trong một thư mục: chỉ loang màu mép, không tách lại
        import glob
        for p in sorted(glob.glob(os.path.join(sys.argv[2], "*.webp"))):
            loang_mau(Image.open(p)).save(p, "WEBP", quality=88, method=6, exact=True)
            print("loang", os.path.basename(p))
        return
    out_dir = sys.argv[1]
    os.makedirs(out_dir, exist_ok=True)
    session = new_session("u2net")
    for arg in sys.argv[2:]:
        src, name = arg.split("=", 1)
        phang = name.endswith(":phang")
        name = name.removesuffix(":phang")
        print(json.dumps(tach(session, src, out_dir, name, phang), ensure_ascii=False))


if __name__ == "__main__":
    main()

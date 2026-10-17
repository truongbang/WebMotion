"""Tạo mục lục và trang catalog cho thư viện style.

Đọc styles/NN_*.md (frontmatter: so, ten, nganh, tu-khoa; mục "Tinh thần", "Gợi ý màu", "Gợi ý font")
và ảnh styles/preview/NN_*.webp, ghi ra:
  styles/00_muc-luc.md   bảng 20 style cho AI đọc đầu tiên
  styles/catalog.html    trang lướt xem có ảnh, bảng màu, font, ô lọc theo ngành

Cách dùng:
    python tao-catalog.py
"""
import glob
import html
import os
import re

GOC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "styles")


def muc(md, ten):
    """Nội dung một mục '## ten' tới mục kế tiếp."""
    m = re.search(rf"^## {re.escape(ten)}.*?$(.*?)(?=^## |\Z)", md, re.S | re.M)
    return m.group(1).strip() if m else ""


def dong_bang(khoi):
    """Các dòng dữ liệu của bảng Markdown đầu tiên trong khối (bỏ dòng tiêu đề và dòng ---)."""
    rows = [l for l in khoi.splitlines() if l.strip().startswith("|")]
    return [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows[2:]]


def doc_the(path):
    md = open(path, encoding="utf-8").read()
    fm = dict(re.findall(r"^([\w-]+):\s*(.+)$", md.split("---")[1], re.M)) if md.startswith("---") else {}
    tinh_than = re.sub(r"\s+", " ", muc(md, "Tinh thần")).strip()
    mau = dong_bang(muc(md, "Gợi ý màu"))
    font = dong_bang(muc(md, "Gợi ý font"))
    hexes = re.findall(r"#[0-9A-Fa-f]{6}\b", " ".join(mau[0])) if mau else []
    return {
        "file": os.path.basename(path), "so": fm.get("so", os.path.basename(path)[:2]).strip(),
        "ten": fm.get("ten", "").strip(), "nganh": fm.get("nganh", "").strip(),
        "tu_khoa": fm.get("tu-khoa", "").strip(), "tinh_than": tinh_than,
        "mau": hexes[:5], "font": [re.sub(r"[*`]", "", c) for c in font[0][1:3]] if font else [],
    }


def main():
    the = [doc_the(p) for p in sorted(glob.glob(os.path.join(GOC, "[0-9][0-9]_*.md"))) if not p.endswith("00_muc-luc.md")]
    # mục lục cho AI
    dong = ["# Mục lục 20 style gợi ý", "",
            "Gợi ý định hướng, không phải khuôn: chọn 2 tới 3 thẻ hợp sản phẩm, đọc kỹ thẻ, rồi biến tấu. "
            "Ảnh xem trước ở `preview/`, trang lướt xem ở `catalog.html`.", "",
            "| Số | Style | Ngành gợi ý | Tinh thần | File |", "|---|---|---|---|---|"]
    for t in the:
        tt = t["tinh_than"].split(". ")[0].rstrip(".") + "."
        dong.append(f"| {t['so']} | {t['ten']} | {t['nganh']} | {tt} | `{t['file']}` |")
    open(os.path.join(GOC, "00_muc-luc.md"), "w", encoding="utf-8").write("\n".join(dong) + "\n")

    # catalog HTML
    the_html = []
    for t in the:
        anh = os.path.splitext(t["file"])[0] + ".webp"
        co_anh = os.path.exists(os.path.join(GOC, "preview", anh))
        chips = "".join(f'<i style="background:{c}" title="{c}"></i>' for c in t["mau"])
        the_html.append(f"""
<article data-k="{html.escape((t['ten'] + ' ' + t['nganh'] + ' ' + t['tu_khoa']).lower())}">
  <div class="img">{f'<img src="preview/{anh}" alt="Ảnh xem trước style {html.escape(t["ten"])}" loading="lazy">' if co_anh else '<span>Chưa có ảnh</span>'}</div>
  <div class="txt">
    <div class="no">{html.escape(t['so'])}</div>
    <h2>{html.escape(t['ten'])}</h2>
    <p class="ng">{html.escape(t['nganh'])}</p>
    <p>{html.escape(t['tinh_than'])}</p>
    <div class="meta"><span class="chips">{chips}</span><span class="f">{html.escape(' + '.join(t['font']))}</span></div>
    <a href="{t['file']}">Mở thẻ</a>
  </div>
</article>""")
    page = f"""<!doctype html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Thư viện style web sản phẩm</title>
<style>
:root{{--bg:#f4f2ee;--card:#fff;--text:#1d1c1a;--muted:#6b6862;--line:#e2ded6;--accent:#1d1c1a}}
@media (prefers-color-scheme:dark){{:root{{--bg:#151413;--card:#1f1e1c;--text:#f1eee8;--muted:#a19d95;--line:#33312d;--accent:#f1eee8}}}}
*{{box-sizing:border-box;margin:0}}
body{{background:var(--bg);color:var(--text);font:15px/1.55 system-ui,"Segoe UI",sans-serif;padding:40px 16px 80px;overflow-x:clip}}
header{{max-width:1320px;margin:0 auto 28px;display:flex;flex-wrap:wrap;gap:16px;justify-content:space-between;align-items:end}}
h1{{font-size:clamp(28px,4vw,44px);line-height:1.1}}
header p{{color:var(--muted);max-width:60ch}}
input{{font:inherit;padding:10px 14px;border:1px solid var(--line);border-radius:10px;background:var(--card);color:var(--text);min-width:260px}}
.grid{{max-width:1320px;margin:0 auto;display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,400px),1fr));gap:20px}}
article{{background:var(--card);border:1px solid var(--line);border-radius:16px;overflow:hidden;display:flex;flex-direction:column}}
.img{{aspect-ratio:16/9;background:var(--line);display:grid;place-items:center;color:var(--muted)}}
.img img{{width:100%;height:100%;object-fit:cover}}
.txt{{padding:18px 20px 20px;display:flex;flex-direction:column;gap:8px;flex:1}}
.no{{font:700 12px/1 ui-monospace,monospace;color:var(--muted)}}
h2{{font-size:20px;line-height:1.2}}
.ng{{color:var(--muted);font-size:13px}}
.meta{{display:flex;justify-content:space-between;gap:12px;align-items:center;margin-top:auto;padding-top:8px;border-top:1px solid var(--line);font-size:13px;color:var(--muted)}}
.chips{{display:flex}} .chips i{{width:22px;height:22px;border-radius:50%;border:2px solid var(--card);margin-left:-6px}} .chips i:first-child{{margin-left:0}}
.txt a{{font-weight:600;font-size:13px}}
.hide{{display:none}}
</style></head><body>
<header><div><h1>Thư viện style web sản phẩm</h1><p>{len(the)} hướng thẩm mỹ gợi ý theo ngành. Đây là điểm xuất phát để biến tấu, không phải khuôn cố định.</p></div>
<input type="search" id="q" placeholder="Lọc theo ngành, ví dụ: mỹ phẩm" aria-label="Lọc style theo ngành"></header>
<main class="grid">{''.join(the_html)}</main>
<script>
document.getElementById('q').addEventListener('input',e=>{{const q=e.target.value.toLowerCase().trim();
document.querySelectorAll('article').forEach(a=>a.classList.toggle('hide',q&&!a.dataset.k.includes(q)));}});
</script></body></html>"""
    open(os.path.join(GOC, "catalog.html"), "w", encoding="utf-8").write(page)
    print(len(the), "thẻ; ghi 00_muc-luc.md và catalog.html")


if __name__ == "__main__":
    main()

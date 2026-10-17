"""Server nhỏ cho bước render: phục vụ thư mục demo (GET) và nhận khung hình PNG từ trình duyệt (POST).

Chạy:  python luu-khung.py "<thư mục lưu PNG thô>"
  POST /luu?dir=desk&name=0001.png   -> <thư mục PNG thô>/desk/0001.png
  POST /json?name=moc-desk.json      -> assets/moc-desk.json
"""
import os
import sys
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(ROOT, "assets")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "dung-video", "khung-tho")
PORT = 8781


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=ROOT, **k)

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def do_POST(self):
        u = urlparse(self.path)
        q = parse_qs(u.query)
        body = self.rfile.read(int(self.headers.get("Content-Length", 0)))
        name = os.path.basename(q.get("name", ["x.bin"])[0])
        if u.path == "/luu":
            d = os.path.join(OUT, os.path.basename(q.get("dir", ["khac"])[0]))
        elif u.path == "/json":
            d = ASSETS
        else:
            self.send_response(404)
            self.end_headers()
            return
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, name), "wb") as f:
            f.write(body)
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"ok")

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    print(f"Phuc vu {ROOT} tai http://127.0.0.1:{PORT}, PNG tho luu vao {OUT}")
    ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()

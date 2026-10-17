---
name: webmotion
description: WebMotion, web sản phẩm biết chuyển động. Dựng website giới thiệu một sản phẩm có 3D (Three.js), cuộn mượt (GSAP ScrollTrigger + Lenis) và hình minh họa sinh bằng AI, chọn hướng thẩm mỹ từ thư viện 20 style gợi ý theo ngành. Dùng khi người dùng nói "làm web giới thiệu sản phẩm", "landing page sản phẩm 3D", "trang sản phẩm xoay 3D", "web cho lon bia, chai, bánh, hộp, thiết bị...", hoặc đưa ảnh sản phẩm và muốn một trang trưng bày.
---

# WebMotion: web sản phẩm biết chuyển động

Đưa tên sản phẩm (có ảnh thì kèm ảnh), skill dẫn đi từ chọn style, sinh ảnh, dựng khối 3D tới tự chấm trước khi giao.

**Tinh thần:** thư viện style là GỢI Ý để lấy cảm hứng, không phải khuôn. Mỗi trang phải có chất riêng của sản phẩm đó. Hai sản phẩm cùng ngành không được ra hai trang giống nhau.

## Thành phần

| Đường dẫn | Nội dung |
|---|---|
| `styles/00_muc-luc.md` | Bảng 20 style: tên, ngành, tinh thần một dòng. Đọc đầu tiên |
| `styles/NN_ten.md` | Thẻ style: màu, font (có tiếng Việt), bố cục, chuyển động, cách đưa 3D, khuôn prompt ảnh, điều nên tránh, nguồn tham khảo |
| `styles/preview/NN_ten.webp` | Ảnh xem trước từng style |
| `styles/catalog.html` | Trang lướt xem 20 style (mở bằng server cục bộ) |
| `templates/khung-trang.html` | Khung kỹ thuật: thư viện ghim phiên bản, cuộn mượt, preloader có đường thoát, chống tràn, reduced motion |
| `templates/san-pham-3d.js` | Khối 3D: `lathe` (lon, chai), `puffy` (đồ ăn, vật dẹt), `box` (hộp), `softShadow`, `dragSpin`, `toScreen`, `lights` (ánh sáng mẫu), `toonMaterial` và `outline` (style phẳng), `followSlot` (3D bám theo ô trong trang) |
| `templates/khung-kiem.html` | Trang nhúng iframe để chụp đúng khổ 1280x720 hoặc 375x812 khi khung trình duyệt nhỏ; `rm=1` ép reduced motion |
| `scripts/` | `tach-nen.py`, `do-dang-tron-xoay.py`, `tao-do-sau.py`, `tao-catalog.py` |
| `reference/01_quy-trinh-anh.md` | Sinh ảnh, tách nền, chọn khối 3D theo dáng sản phẩm |
| `reference/02_checklist-cham.md` | Tự chấm thẩm mỹ, tiếng Việt, kỹ thuật, số liệu |

## Quy trình

### Bước 1. Brief (5 dòng, viết vào tờ định hướng ở đầu file HTML, trước khi làm gì khác)
1. Sản phẩm, thương hiệu, ngành. Thương hiệu có phải của người dùng không.
2. Người xem là ai, cần cảm thấy gì sau 5 giây đầu.
3. Thông số có nguồn (chữ in trên sản phẩm, tài liệu người dùng đưa). Thiếu thì ghi `Cần xác nhận lại`, không tự điền.
4. Câu chuyện 4 tới 6 nhịp cuộn (ví dụ: mở màn, xoay khoe nhãn, chi tiết, cách dùng, kêu gọi).
5. Nơi lưu. Người dùng chưa chỉ thì hỏi; gợi ý một thư mục con mới trong dự án hiện tại, dạng `NN-ten-san-pham/` (liệt kê thư mục để lấy số tiếp theo).

### Bước 2. Chọn style
- Đọc `styles/00_muc-luc.md`, chọn 2 tới 3 thẻ hợp nhất. Có thể đề xuất pha (ví dụ "11 Kỹ thuật bản vẽ, mượn nhịp chuyển động của 01 Điện ảnh tối").
- Hỏi người dùng bằng `AskUserQuestion`, phương án đề xuất đặt đầu, mỗi phương án nêu một ưu một nhược, kèm đường dẫn ảnh xem trước. Người dùng đã chỉ định style thì bỏ bước hỏi.
- Sau khi chọn: đọc kỹ thẻ, rồi **tìm một chi tiết riêng của sản phẩm** làm họa tiết xuyên suốt (hình trên nhãn, chất liệu, nguồn gốc, con số đặc trưng). Đây là thứ giúp trang không giống trang mẫu.
- Ghi "tờ định hướng" dạng chú thích ở đầu file HTML: style gốc, chỗ biến tấu, họa tiết riêng, 3 màu, 2 font, nhịp chuyển động.

### Bước 3. Ảnh
Theo `reference/01_quy-trinh-anh.md`:
- Ảnh sản phẩm để dựng 3D (nền xám phẳng), tách nền, đo dáng hoặc tạo độ phồng.
- **4 tới 6 ảnh minh họa** theo khuôn prompt của thẻ style, ảnh đầu làm `ref_image` cho các ảnh sau. Chia gợi ý: hero (chừa khoảng trống ở chỗ sẽ đặt sản phẩm 3D), cảnh người dùng sản phẩm, họa tiết hoặc chất liệu nền, không khí (đêm, thiên nhiên, nơi xuất xứ), cận cảnh chi tiết.
- Ảnh có sản phẩm của thương hiệu thật: ghi trong prompt "plain unbranded [PRODUCT], no text, no logo" để AI không vẽ sai nhãn. Sản phẩm thật chỉ xuất hiện qua khối 3D dựng từ ảnh gốc.
- Dự trù thời gian: mỗi ảnh khoảng 70 tới 90 giây.
- Sinh ảnh bằng công cụ tạo ảnh đang có (ví dụ MCP `chatgpt-image`, có tham số `ref_image`). Không có công cụ thì xin người dùng ảnh. Công cụ có phí thì hỏi người dùng trước.

### Bước 4. Dựng trang
- Chép `templates/khung-trang.html` và `templates/san-pham-3d.js` vào thư mục trang; đổi tên HTML theo `NN_ten.html`.
- Giữ phần kỹ thuật của khung. Thay toàn bộ phần thẩm mỹ theo tờ định hướng: token màu, font, bố cục từng section, ánh sáng 3D, kiểu chuyển động.
- Bố cục hero không mặc định "chữ trái, sản phẩm phải": chọn theo thẻ style.
- Chuyển động 3D: chỉ tween lên đối tượng trạng thái `st`, không tween thẳng `root.position` (ticker ghi đè). Vị trí theo chặng dùng bảng `VIEWS` (desktop, điện thoại) hoặc `followSlot()`.
- Section có nền đục (khối màu, ảnh) mà sản phẩm phải nổi lên trên: đọc ghi chú "Xếp lớp" trong CSS của khung.
- Style phẳng, toon (04, 05, 08...): `setupRenderer(..., {tone:"none"})`, `toonMaterial()`, `outline()`.
- Thư viện ghim phiên bản: three 0.170.0, gsap 3.13.0, lenis 1.3.11 (đã chạy ổn trong các mẫu). Luôn có Lenis và scrub dạng số.

### Bước 5. Tự chấm
Theo `reference/02_checklist-cham.md`, bằng trình duyệt trong app, ở 2 khổ desktop và 375px. Khung trình duyệt nhỏ thì chép `templates/khung-kiem.html` vào thư mục trang (thư mục con `_kiem/`) để chụp đúng khổ. Sửa tới khi đạt.

### Bước 6. Báo cáo
- Đường dẫn tuyệt đối các file đã tạo.
- Style đã dùng và chỗ biến tấu.
- Hiệu ứng chính.
- Điểm `Cần xác nhận lại`.
- Hạn chế đã biết (mặt sau soi gương, chữ sát mép giãn...).

## Ràng buộc
- Không cài Playwright, Puppeteer hay trình duyệt tự động. Xem trang bằng trình duyệt trong app, chạy `python -m http.server` để phục vụ file.
- Không deploy, không đăng lên mạng khi chưa được người dùng đồng ý. Thương hiệu thật không phải của người dùng thì chỉ chạy cục bộ, có dòng "trang demo".
- Không lấy logo, ảnh trên mạng.
- Không dùng dấu gạch dài (U+2014) hay gạch nối en (U+2013) trong nội dung; thay bằng dấu phẩy, hai chấm hoặc tách câu.
- Muốn làm ảnh dàn trang từng section trước khi code: có thể dùng thêm skill `imagegen-frontend-web`. Muốn soi thẩm mỹ kỹ hơn: `design-taste-frontend`. Cả hai là tùy chọn.

## Bổ sung style
Thêm thẻ mới: chép khuôn của một thẻ có sẵn, đặt số tiếp theo, thêm một dòng vào `styles/00_muc-luc.md`, sinh ảnh xem trước vào `styles/preview/`, rồi chạy `python scripts/tao-catalog.py` để cập nhật catalog.

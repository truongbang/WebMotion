# WebMotion: web sản phẩm biết chuyển động

Trang giới thiệu và thư viện style: **https://andyluu98.github.io/WebMotion/**

Plugin Claude Code dựng website giới thiệu một sản phẩm: khối 3D xoay được (Three.js), cuộn mượt (GSAP ScrollTrigger + Lenis), hình minh họa sinh bằng AI, hướng thẩm mỹ chọn từ **20 style gợi ý theo ngành**, có bước tự chấm trước khi giao.

```
Dùng skill webmotion làm web giới thiệu sản phẩm [tên sản phẩm], style tùy chọn
```

## Demo

| Demo | Kỹ thuật |
|---|---|
| [Bánh mì, tách từng lớp một](https://andyluu98.github.io/WebMotion/demo/banh-mi-tach-lop/) | Ổ bánh phồng 3D từ ảnh AI, cuộn thì xoay, tách 7 lớp có nhãn rồi ráp lại, kéo để xoay |
| [Ánh sáng cũng có hình khối](https://andyluu98.github.io/WebMotion/demo/dieu-khac-anh-sang/) | Khối nút thắt bóng như thủy tinh dựng bằng code, di chuột để uốn |
| [Đeo một tuần trăng trên cổ tay](https://andyluu98.github.io/WebMotion/demo/dong-ho-tuan-trang/) | Nền video 3D tua theo cuộn kiểu Apple: dựng cảnh bằng Three.js, xuất chuỗi ảnh WebP, vẽ lên canvas; tách 10 lớp có chú thích bám theo. Công cụ dựng video ở `demo/dong-ho-tuan-trang/dung-video/` |

[![Demo bánh mì tách lớp](site/demo/banh-mi-tach-lop.webp)](https://andyluu98.github.io/WebMotion/demo/banh-mi-tach-lop/)

Thương hiệu, giá và số liệu trong demo đều là giả định.

## Cài đặt

```bash
claude plugin marketplace add andyluu98/WebMotion
claude plugin install webmotion@webmotion
```

Trong một phiên Claude Code: `/plugin marketplace add andyluu98/WebMotion` rồi `/plugin install webmotion@webmotion`.

Gói Python cho bước tách nền, dựng khối (Python 3.10 trở lên):

```bash
pip install -r skills/webmotion/scripts/requirements.txt
```

Chưa muốn cài? Vào trang giới thiệu, bấm **Chép thẻ** ở style bất kỳ rồi dán vào AI nào cũng được.

## Quy trình

| Bước | Việc |
|---|---|
| 1 | Brief 5 dòng: sản phẩm, người xem, cảm xúc, thông số có nguồn, câu chuyện 4 tới 6 nhịp cuộn |
| 2 | Chọn 2 tới 3 style gần nhất, tìm một chi tiết riêng của sản phẩm để biến tấu |
| 3 | Sinh 4 tới 6 ảnh minh họa theo khuôn prompt của style, ảnh đầu làm ảnh mẫu cho các ảnh sau |
| 4 | Tách nền, dựng khối 3D theo dáng: tròn xoay (lon, chai), thổi phồng (đồ ăn, vật dẹt), hộp |
| 5 | Dựng trang trên khung kỹ thuật có sẵn: cuộn mượt, nhiều chặng, đổi phiên bản, chống tràn |
| 6 | Tự chấm: thẩm mỹ, chữ tiếng Việt, kỹ thuật (375px, console), số liệu có nguồn |

## 20 style

Điện ảnh tối, Tối giản Thụy Sĩ, Tạp chí sang, Pop khối màu, Poster retro 70, Hữu cơ tự nhiên, Bento công nghệ, Vẽ tay vui nhộn, Y tế sạch, Tài chính vững chãi, Kỹ thuật bản vẽ, Kiến trúc ánh sáng, Ẩm thực ấm cúng, Thể thao năng lượng, Thời trang thể nghiệm, Di sản Á Đông, Tương lai Y2K, Xanh bền vững, Phiêu lưu địa hình, Học tập thân thiện.

Mỗi thẻ có bảng màu đã kiểm tương phản, cặp font có tiếng Việt, gợi ý bố cục, chuyển động, cách đưa 3D vào, khuôn prompt ảnh, điều nên tránh, website tham khảo. Thẻ là gợi ý định hướng, không phải khuôn.

## Cấu trúc

```
.claude-plugin/             marketplace.json, plugin.json
skills/webmotion/
  SKILL.md                  quy trình
  styles/                   20 thẻ style, ảnh xem trước, catalog.html
  templates/                khung trang, khối 3D (san-pham-3d.js), khung kiểm
  scripts/                  tách nền, đo dáng tròn xoay, tạo độ phồng, tạo catalog
  reference/                quy trình ảnh, checklist chấm
index.html, site/           trang giới thiệu (GitHub Pages)
```

## Ghi chú

- Ảnh xem trước tạo bằng AI, dùng thương hiệu hư cấu.
- Website trong mục tham khảo thuộc chủ sở hữu tương ứng, chỉ dẫn link để học cách làm; tra ngày 17/10/2026, nhiều dòng còn ghi `Cần xác nhận lại`.
- Thư viện tải qua CDN, ghim phiên bản: three 0.170.0, gsap 3.13.0, lenis 1.3.11.

Giấy phép MIT.

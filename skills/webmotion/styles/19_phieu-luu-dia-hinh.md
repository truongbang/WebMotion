---
so: 19
ten: Phiêu lưu, bản đồ địa hình
nganh: tour du lịch, đồ dã ngoại, leo núi, cắm trại, túi balo, áo khoác outdoor, xe đạp, ứng dụng bản đồ
tu-khoa: topographic map web design, outdoor adventure website, expedition field guide
---
# 19. Phiêu lưu, bản đồ địa hình

> Gợi ý định hướng, không phải khuôn. Đổi màu theo thương hiệu, pha với style khác nếu hợp sản phẩm.

## Tinh thần
Người xem thấy như cầm cuốn sổ tay thám hiểm và tấm bản đồ giấy sắp đi đâu đó: háo hức, bụi đường, đáng tin. Hợp tour và đồ dã ngoại vì sản phẩm gắn với địa điểm, độ cao, thời tiết; đường đồng mức và tọa độ kể điều đó rất tự nhiên.

## Gợi ý màu
| Bảng | Nền | Bề mặt | Chữ | Nhấn | Hợp khi |
|---|---|---|---|---|---|
| Giấy bản đồ | #EFE4CC | #F8F0DD | #2B2A1F (11.4:1) | #B3410F cam đất (4.5:1 trên nền, chữ trắng trên nút 5.7:1) | Tour, đồ trekking, đồ cắm trại |
| Đêm cắm trại | #14201B | #1E2F27 | #EFE6D2 (13.5:1) | #F2A33A ánh lửa (8.0:1, chữ tối trên nút 8.0:1) | Lều, đèn, túi ngủ, tour đêm |
| Núi tuyết | #F2F5F6 | #FFFFFF | #14232B (14.7:1) | #C73E15 (4.6:1, chữ trắng trên nút 5.1:1) | Áo khoác, giày leo núi, thiết bị chuyên nghiệp |

## Gợi ý font
| Cặp | Tiêu đề | Nội dung | Ghi chú (tiếng Việt: có/không) |
|---|---|---|---|
| A | Saira Extra Condensed (800, viết hoa) | Roboto Mono | Có tiếng Việt, đã kiểm cả hai. Mono dùng cho tọa độ, độ cao; khác Barlow Condensed của thẻ 01 |
| B | Roboto Slab | Noto Sans | Có tiếng Việt, đã kiểm cả hai. Chân vuông chắc, kiểu sổ tay |
| C | Oswald | Bitter | Có tiếng Việt, đã kiểm cả hai. Hợp tem, nhãn, bảng chỉ đường |

## Bố cục
- Nền giấy có đường đồng mức rất mờ (độ mờ 6 tới 10%) chạy sau toàn trang; ô lưới tọa độ ở mép.
- Tiêu đề `clamp(3rem, 10vw, 10rem)`, viết hoa, chữ ép; kèm nhãn nhỏ dạng "21.0285 N, 105.8542 E / 1,200 m".
- Mỗi sản phẩm hoặc điểm đến là một "điểm dừng" có số thứ tự trên bản đồ, đi kèm thẻ thông số (khối lượng, chịu nước, độ khó, thời gian đi).
- Tem, huy hiệu tròn, la bàn nhỏ làm trang trí; viền đứt nét như đường mòn nối các khối.
- Dải thông tin chuyến đi: bảng ngắn kiểu lịch trình (ngày, quãng đường, nơi nghỉ).

## Chuyển động
- Nhịp vừa, có hướng đi. `ease: "power2.inOut"`, mọi thứ dịch theo hướng "tiến lên".
- Đường mòn (SVG path) vẽ dần theo cuộn (`strokeDashoffset`, `scrub: 0.6`) nối các điểm dừng; sản phẩm đổi theo từng điểm.
- `pin` một bản đồ lớn, `scrub: 0.6` cho camera bản đồ dịch và phóng vào từng khu vực.
- Con số độ cao và quãng đường đếm lên khi đến điểm dừng; cờ hoặc ghim rơi nhẹ vào vị trí (`ease: "bounce.out"` một lần).
- Hiệu ứng dày dặn nhưng không rườm: bỏ hiệu ứng lấp lánh.

## Đưa 3D vào
- Địa hình 3D thấp-poly dựng bằng `PlaneGeometry` dịch đỉnh theo noise, tô như bản đồ đường đồng mức; sản phẩm (balo, giày, lều) đặt trên đỉnh hoặc cạnh bản đồ và xoay khi chuyển điểm dừng.
- Ánh sáng giờ vàng, một đèn mặt trời thấp tạo bóng dài; vật liệu vải nhám có `normalMap`, kim loại chải cho móc khóa, dây khóa.
- Hậu cảnh: sương mù mỏng (`fog`) làm xa mờ, mây trôi chậm hoặc đom đóm cho cảnh đêm.

## Hình minh họa
Khuôn prompt TIẾNG ANH, dán chung cho mọi ảnh: "outdoor adventure photography, golden hour light, 35mm lens, natural weathered textures, muted earthy palette with [BRAND COLOR] as the single pop color, slight film grain, authentic not staged, vintage expedition feel".
- Hero: "[PRODUCT] resting on a rocky summit overlooking layered mountain ridges at sunrise, soft haze, a topographic map and compass nearby, wide composition, 35mm, no text".
- Cảnh dùng sản phẩm: "Hiker using [PRODUCT] on a misty forest trail in northern Vietnam highlands, dirt-stained gear, candid moment, side light through trees, [BRAND COLOR] detail on the product".
- Họa tiết, chất liệu nền: "Seamless topographic contour-line map pattern on aged cream paper, faint coffee stains and fold creases, thin brown lines with occasional [BRAND COLOR] marker, flat top-down lighting".

## Ảnh xem trước
"Website hero section screenshot, desktop 16:9, outdoor gear brand 'TRAILMARK', aged cream topographic map paper background with faint contour lines, huge condensed uppercase headline 'FIND THE LONG WAY', an orange-red backpack standing on a low-poly 3D mountain with a dotted trail path, coordinate labels in monospace, round compass badge, top menu (Packs, Tents, Trips, Journal), one rust-orange button, field-guide feel, no real brand logos."

## Nên tránh
- Chụp ảnh bản đồ thật của Google hoặc dữ liệu bản đồ có bản quyền; dùng đường đồng mức tự vẽ hoặc dữ liệu mở có ghi nguồn.
- Nền giấy cũ quá bẩn, lem làm chữ khó đọc; giữ chữ chính trên nền sạch có tương phản trên 4.5:1.
- Ngập huy hiệu, tem, chữ viết tay: rơi sang Poster retro 70 (05) hoặc Hữu cơ (06).
- Tọa độ, độ cao, quãng đường ghi cho vui; chỉ ghi số thật của chuyến đi hoặc sản phẩm.
- Quá nhiều hiệu ứng làm mất cảm giác thực địa chắc chắn.

## Nguồn tham khảo (tra 17/10/2026)
| Website | Link | Học được gì |
|---|---|---|
| Arc'teryx | https://www.arcteryx.com | Menu xếp theo hoạt động (trượt tuyết, chạy địa hình, leo núi); tên sản phẩm ngắn; giọng điềm tĩnh cao cấp ("Speak in turns"). Học: tổ chức theo địa hình sử dụng. Màu, bố cục thật Cần xác nhận lại |
| Komoot | https://www.komoot.com | Tiêu đề "Explore beyond the map"; khối ảnh xen chữ về lập kế hoạch, khám phá; CSS dùng font Satoshi và Nohemi; mã trang có Lenis. Học: tuyến đường và bộ sưu tập làm nội dung chính |
| Patagonia | https://www.patagonia.com | CSS dùng họ font Avenir Next; trang truy cập được (HTTP 200). Nội dung, hình ảnh và giọng điệu chưa đọc được: Cần xác nhận lại |

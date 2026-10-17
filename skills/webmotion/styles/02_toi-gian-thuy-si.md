---
so: 02
ten: Tối giản Thụy Sĩ, lưới chặt
nganh: nội thất, kiến trúc, phần mềm B2B, thiết kế công nghiệp
tu-khoa: swiss grid, helvetica minimal, rational layout
---
# 02. Tối giản Thụy Sĩ, lưới chặt

> Gợi ý định hướng, không phải khuôn. Đổi màu theo thương hiệu, pha với style khác nếu hợp sản phẩm.

## Tinh thần
Như một cuốn catalogue được sắp bằng thước kẻ: mọi thứ thẳng hàng, nền sáng, chữ đậm rõ, ảnh sản phẩm là điểm duy nhất có màu. Người xem thấy thông minh, có trật tự, đáng tin, nên hợp nội thất, kiến trúc, phần mềm B2B nơi sản phẩm tự nói chuyện.

## Gợi ý màu
| Bảng | Nền | Bề mặt | Chữ | Nhấn | Hợp khi |
|---|---|---|---|---|---|
| Giấy và đỏ Thụy Sĩ | #F5F5F2 | #FFFFFF | #111111 | #D50011 | Nội thất, thiết kế công nghiệp |
| Xám bê tông, xanh cobalt | #EDEEEF | #FFFFFF | #0F1115 | #0047FF | Phần mềm B2B, kiến trúc |
| Trắng, đen, vàng | #FFFFFF | #F0F0F0 | #000000 | #FFD400 | Công cụ, thiết bị kỹ thuật |

Chữ trên nền đạt 16.3:1 tới 21:1; đỏ và cobalt trên nền đạt từ 5:1. Vàng #FFD400 chỉ dùng làm nền nút hoặc vạch, chữ trên vàng luôn đen (13.2:1), không dùng vàng làm màu chữ.

## Gợi ý font
| Cặp | Tiêu đề | Nội dung | Ghi chú (tiếng Việt: có/không) |
|---|---|---|---|
| 1 | Inter Tight (600, 700) | IBM Plex Mono (400) cho nhãn, số | Có tiếng Việt cả hai; Inter Tight gần Helvetica, hợp lưới chặt |
| 2 | Hanken Grotesk (600, 800) | Space Mono (400) | Có tiếng Việt cả hai |
| 3 | Familjen Grotesk (600) | IBM Plex Sans (400, 500) | Có tiếng Việt cả hai; font có cá tính nhẹ, đỡ khô |

## Bố cục
- Lưới 12 cột cố định, lề và khoảng cách bội của 8px; nhìn thấy được các cột bằng vạch mảnh 1px (`border-top`) ngăn từng khu.
- Căn trái toàn bộ, lề phải để rách; một cột chữ hẹp (khoảng 40 tới 60 ký tự) đứng cạnh ảnh lớn.
- Tiêu đề `clamp(2.5rem, 6vw, 6rem)` đậm, giãn chữ hơi âm (`-0.02em`), dòng sát; nhãn và số mục dạng chữ nhỏ viết hoa hoặc mono.
- Mỗi sản phẩm một khối: số thứ tự lớn (01, 02...) bên trái, tên và thông số bên phải theo bảng hai cột.
- Ảnh vuông hoặc tỉ lệ 4:3, góc vuông, không bo, không bóng đổ.

## Chuyển động
- Nhịp nhanh gọn, chính xác: ease `power2.out`, 0.5 tới 0.8s; không nảy, không xoay.
- Khối hiện bằng `clipPath` mở theo cạnh hoặc trượt 16px, `stagger: 0.05`, đi theo hàng của lưới.
- Vạch kẻ mảnh vẽ ra theo cuộn (`scaleX` từ 0 lên 1, `transformOrigin: left`), `scrub: 0.6`.
- Số mục đếm hoặc đổi theo mốc cuộn (`ScrollTrigger` `onEnter`), nhịp đều như bộ đếm.
- Một cảnh `pin` duy nhất cho sản phẩm 3D, các phần khác để cuộn tự nhiên.

## Đưa 3D vào
- Sản phẩm đặt giữa khung trắng, ánh sáng đều mềm như chụp catalogue, bóng đổ nhạt dưới chân; nền 3D cùng màu nền trang.
- Vật liệu thật, nhìn rõ chất: gỗ, kim loại chải, vải, nhựa mờ; màu sắc ít, chỉ một màu nhấn trên chi tiết nhỏ.
- Camera trực giao (`OrthographicCamera`) cho góc nhìn như bản vẽ, xoay theo từng bước 90 độ khi cuộn; không hậu cảnh trang trí.

## Hình minh họa
Khuôn prompt TIẾNG ANH:
- Hero: `Minimalist catalogue photograph of [PRODUCT] centered on a seamless off-white background, soft even daylight, straight-on orthographic-like framing, 70mm lens, crisp edges, tiny [BRAND COLOR] detail as the only color accent, lots of negative space, Swiss design aesthetic.`
- Cảnh dùng sản phẩm: `Quiet architectural interior with [PRODUCT] placed against a plain white wall, natural window light, wide 35mm lens, strict symmetrical composition, muted neutral palette with one [BRAND COLOR] accent, no clutter, editorial design magazine look.`
- Họa tiết, chất liệu nền: `Flat off-white paper texture with a fine light-grey 12-column grid overlay and a single thin [BRAND COLOR] line, matte, very low contrast, no objects.`

## Ảnh xem trước
`Website homepage hero section screenshot, desktop 16:9. Swiss minimalist grid style for a fictional modular shelving brand "Rasterhaus": off-white background, thin top menu (Systems, Projects, Journal, Contact), large bold grotesque headline "Order, made visible.", small monospace labels, visible thin grid lines, a clean photo of a white modular shelf in a calm interior at right, one red accent link. No real brand logos.`

## Nên tránh
- Thêm gradient, bóng đổ lớn, góc bo to: phá sự chính xác, lẫn sang style pop hoặc SaaS đại trà.
- Căn giữa mọi thứ: mất trật tự lưới, trông như mẫu có sẵn.
- Dùng nhiều hơn một màu nhấn: loãng cấu trúc.
- Để cột chữ chạy quá dài (hơn 80 ký tự) chỉ vì "có nhiều khoảng trắng".
- Bắt chước Thụy Sĩ nhưng lệch lưới 1 tới 2px: lỗi nhỏ nhưng làm style hỏng ngay.

## Nguồn tham khảo (tra ngày 17/10/2026)
| Website | Link | Học được gì |
|---|---|---|
| Vitsoe | https://www.vitsoe.com/rw | Nền trắng, tiêu đề chữ không chân đậm, hai cột chữ và ảnh, vạch mảnh dưới menu, chỉ một màu xanh cho liên kết "Learn more", lời kêu gọi ngắn ("Start small. Add to it.") |
| Golden Suisse | https://www.goldensuisse.com/ | Đạt Site of the Day ngày 16/08/2020 (đã đọc ở https://www.awwwards.com/sites/golden-suisse); trang nguồn ghi mô tả "Private Swiss company". Bố cục chi tiết: Cần xác nhận lại (ảnh chụp chỉ thấy màn tải) |
| Linear | https://linear.app/ | Nền gần đen #08090a (theo thẻ theme-color), menu mảnh, sạch, ít trang trí; dùng như tham chiếu cho bản tối của style này. Bố cục lưới: Cần xác nhận lại |

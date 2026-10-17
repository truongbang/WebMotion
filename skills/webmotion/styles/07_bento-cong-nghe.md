---
so: 07
ten: Lưới bento công nghệ
nganh: SaaS, thiết bị điện tử, phụ kiện công nghệ, app di động, đồ thông minh
tu-khoa: bento grid, tech product tiles, modular cards
---
# 07. Lưới bento công nghệ

> Gợi ý định hướng, không phải khuôn. Đổi màu theo thương hiệu, pha với style khác nếu hợp sản phẩm.

## Tinh thần
Như hộp cơm bento: mỗi ngăn một món, ngăn to ngăn nhỏ xếp khít nhau thành một bức tranh gọn. Người xem quét một lượt là nắm được tính năng, thấy hiện đại, ngăn nắp, nên hợp SaaS, thiết bị điện tử nơi cần giới thiệu nhiều điểm mạnh mà không rối.

## Gợi ý màu
| Bảng | Nền | Bề mặt | Chữ | Nhấn | Hợp khi |
|---|---|---|---|---|---|
| Đêm xanh | #0B0D12 | #151922 | #EDF0F7 | #6C8CFF | SaaS, công cụ lập trình, thiết bị chơi game |
| Trắng bento | #F4F5F7 | #FFFFFF | #12141A | #3B5BFF | Phụ kiện, app tiêu dùng, thiết bị gia đình thông minh |
| Tím dịu | #0E0B14 | #1A1424 | #F1ECFA | #B07CFF | Âm thanh, AI, sáng tạo nội dung |

Chữ trên nền đạt 16.8:1 tới 17.0:1, trên thẻ bề mặt đạt từ 15.4:1; màu nhấn trên nền đạt từ 4.6:1. Chữ trên nút nhấn: bảng 1 và 3 dùng chữ nền tối (6.1:1, 6.5:1), bảng 2 dùng chữ trắng (5.1:1).

## Gợi ý font
| Cặp | Tiêu đề | Nội dung | Ghi chú (tiếng Việt: có/không) |
|---|---|---|---|
| 1 | Geist (600) | JetBrains Mono (400) cho nhãn, số | Có tiếng Việt cả hai; gọn, hiện đại |
| 2 | Plus Jakarta Sans (700, 800) | Onest (400) | Có tiếng Việt cả hai; tròn, thân thiện cho app tiêu dùng |
| 3 | Manrope (700, 800) | IBM Plex Mono (400) | Có tiếng Việt cả hai |

## Bố cục
- Lưới 4 cột (máy tính) và 2 cột (điện thoại); ô lớn chiếm 2x2 hoặc 2x1, ô nhỏ 1x1; khoảng cách đều 12 tới 16px (`gap`).
- Thẻ bo góc 20 tới 28px, nền bề mặt hơi khác nền trang, viền 1px mờ (`rgba(255,255,255,0.08)` trên nền tối), bóng rất nhẹ.
- Mỗi ô một ý: tiêu đề ngắn (một câu), một hình minh họa hoặc con số lớn, tối đa hai dòng mô tả.
- Ô hero đặt sản phẩm 3D rộng nhất; các ô còn lại cho tính năng, số đo (pin, tốc độ), ảnh chụp giao diện, trích lời khách.
- Tiêu đề trang `clamp(2.5rem, 6vw, 5.5rem)`, đậm vừa; nhãn nhỏ dạng mono viết hoa phía trên mỗi ô.

## Chuyển động
- Nhịp gọn nhanh, mượt: ease `power3.out`, 0.6 tới 0.9s, `stagger` từng ô `0.07` theo hàng.
- Ô hiện lần lượt kiểu "xếp ô": `scale` 0.94 về 1 kèm fade, `start: "top 85%"` cho cả lưới.
- Hover: ô nâng 4px, viền sáng lên, có đốm sáng bám theo con trỏ (radial gradient theo `mousemove`, dùng `gsap.quickTo`).
- Một ô lớn `pin` kèm `scrub: 0.6`: sản phẩm xoay đổi góc, các ô xung quanh đổi nội dung theo từng bước cuộn.
- Số liệu (pin 40 giờ, 120 g) đếm lên khi ô vào khung, chỉ chạy một lần; tắt khi `prefers-reduced-motion`.

## Đưa 3D vào
- Mỗi ô có thể là một "cửa sổ" 3D nhỏ: cùng một sản phẩm nhìn từ góc khác (cận cảnh cổng, nút, mặt lưng), dùng chung một `renderer` và `scissor` để nhẹ máy.
- Ánh sáng studio sạch, đèn viền màu nhấn nhẹ; vật liệu nhôm anod, nhựa mờ, kính màn hình phát sáng (`emissive`).
- Hậu cảnh: lưới điểm mờ, vài đường sáng chạy theo cạnh thẻ, gradient lớn nhòe sau ô hero; giữ độ sáng thấp để chữ rõ.

## Hình minh họa
Khuôn prompt TIẾNG ANH:
- Hero: `Premium tech product render of [PRODUCT] floating at a slight angle on a deep dark gradient background, soft studio key light with a subtle [BRAND COLOR] rim glow, anodized aluminum and matte plastic materials, crisp reflections, 85mm lens, clean negative space, high-end hardware launch look.`
- Cảnh dùng sản phẩm: `Clean desk setup photo featuring [PRODUCT] beside a laptop with soft ambient light, minimal modern interior, 35mm lens, shallow depth of field, dark neutral palette with [BRAND COLOR] accent screen glow, uncluttered and sharp.`
- Họa tiết, chất liệu nền: `Subtle dark grid of fine dots with a soft blurred [BRAND COLOR] gradient orb in one corner, matte, very low contrast, seamless, abstract, no objects, no text.`

## Ảnh xem trước
`Website homepage hero section screenshot, desktop 16:9. Bento grid tech style for a fictional smart speaker brand "Nimbus One": dark navy background, slim top menu (Product, Features, Specs, Buy), large headline "Sound that fits your room.", a bento grid of rounded cards: one large card with a sleek white speaker, others with short stat tiles (40h battery, Wi-Fi 6, voice control), a soft blue glow, small mono labels. No real brand logos.`

## Nên tránh
- Ô to nhỏ ngẫu nhiên, không thẳng hàng: lưới phải khít, mọi cạnh trùng nhau.
- Nhồi chữ dài trong ô: bento sống bằng câu ngắn và con số lớn.
- Mỗi ô một màu khác nhau, nhiều gradient chói: lẫn sang style pop hoặc Y2K.
- Dùng khi chỉ có một sản phẩm đơn giản, ít tính năng: ô trống sẽ khiến trang rỗng và giả tạo.
- Đặt cả chục canvas 3D riêng biệt: nặng máy, giật; dùng một renderer chung hoặc ảnh tĩnh cho ô phụ.

## Nguồn tham khảo (tra ngày 17/10/2026)
| Website | Link | Học được gì |
|---|---|---|
| Raycast | https://www.raycast.com/ | Mã nguồn trang chủ có thành phần "bento" (lưới nhiều cột, ô "bentoItem" gồm tiêu đề và vùng hình minh họa, ví dụ ô "AI Chat"). Màu và font: Cần xác nhận lại (chưa chụp được màn hình) |
| Apple MacBook Pro | https://www.apple.com/macbook-pro/ | Đầu trang nền đen, tiêu đề trắng có chữ chuyển màu nhẹ, nút giá bo tròn kèm nút xanh "Buy"; mã nguồn có thẻ lớp "tile tile-rounded" cho các ô tính năng phía dưới. Phần dưới trang chưa chụp: Cần xác nhận lại |
| Eddie | https://www.awwwards.com/sites/eddie | Trang Awwwards của Eddie (Site of the Day ngày 05/10/2025) mô tả: kết hợp lưới bento, hoạt ảnh 3D và thiết kế hộp thân thiện với nhân vật dẫn đường. Site gốc https://eddie.eco/ không mở được từ máy em (curl lỗi), nên chưa xem trực tiếp |

Ghi chú: link thứ ba là trang Awwwards, không phải site gốc.

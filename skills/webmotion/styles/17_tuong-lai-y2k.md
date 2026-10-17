---
so: 17
ten: Tương lai Y2K, ánh chrome
nganh: âm nhạc, sự kiện, lễ hội, đồ công nghệ giới trẻ, tai nghe, phụ kiện, game
tu-khoa: Y2K futurism chrome, liquid metal 3D web, retro future bubble UI
---
# 17. Tương lai Y2K, ánh chrome

> Gợi ý định hướng, không phải khuôn. Đổi màu theo thương hiệu, pha với style khác nếu hợp sản phẩm.

## Tinh thần
Người xem thấy như đầu những năm 2000 tưởng tượng về tương lai: kim loại bóng, bong bóng, ngôi sao bốn cánh, giao diện trong suốt. Hợp âm nhạc, sự kiện, đồ công nghệ giới trẻ vì vừa hoài niệm vừa sáng, và chrome phản chiếu rất ăn với 3D.

## Gợi ý màu
| Bảng | Nền | Bề mặt | Chữ | Nhấn | Hợp khi |
|---|---|---|---|---|---|
| Chrome đêm | #0B0D17 | #171B2E | #EEF1FF (17.2:1) | #7DF9FF cyan (15.6:1, chữ tối trên nút 15.6:1) | Âm nhạc điện tử, lễ hội đêm, tai nghe |
| Bạc kẹo | #E6E9F2 | #FFFFFF | #14172B (14.6:1) | #3B3BFF xanh điện (5.3:1, chữ trắng trên nút 6.5:1) | Đồ công nghệ, app giới trẻ, phụ kiện bạc |
| Hồng bong bóng | #FFD6F0 | #FFF0FA | #2B0A3D (13.3:1) | #5B21E8 tím (5.7:1, chữ trắng trên nút 7.4:1) | Sự kiện, thời trang trẻ, đồ uống màu sắc |

Gradient ánh kim (bạc, xanh, hồng) chỉ dùng cho khối trang trí lớn, không đặt chữ nhỏ lên trên.

## Gợi ý font
| Cặp | Tiêu đề | Nội dung | Ghi chú (tiếng Việt: có/không) |
|---|---|---|---|
| A | Unbounded (bo tròn, rộng) | Space Grotesk | Có tiếng Việt, đã kiểm cả hai |
| B | Chakra Petch (góc cắt kiểu kỹ thuật) | Lexend | Có tiếng Việt, đã kiểm cả hai |
| C | Tektur | Reddit Mono | Có tiếng Việt, đã kiểm cả hai. Reddit Mono dùng cho nhãn nhỏ, số |

## Bố cục
- Căn giữa, đối xứng, sản phẩm ở tâm; chữ khổng lồ chạy vòng quanh hoặc xếp sau sản phẩm.
- Tiêu đề `clamp(3rem, 9vw, 9rem)`, chữ rộng, viết hoa hoặc viết thường toàn bộ, có thể bao viền chrome (dùng ảnh nền kẹp chữ `background-clip: text`).
- Thẻ kính mờ (`backdrop-filter: blur(16px)`, viền trắng 1px độ mờ 40%) cho thông số và nút.
- Chi tiết trang trí: ngôi sao bốn cánh, mắt cáo thanh mảnh, dấu cộng, chữ "(c) 2026", tem số seri nhỏ.
- Nút bo tròn hình viên thuốc, có bóng nổi và viền sáng phía trên như nút gel.

## Chuyển động
- Nhịp nhanh, nảy nhẹ. `ease: "back.out(1.7)"` cho thẻ và nút, `stagger: 0.08`.
- Chữ chrome trượt gradient qua lại theo cuộn (`backgroundPositionX`, `scrub: 0.6`).
- `ScrollTrigger` pin phần giới thiệu; sản phẩm 3D xoay đúng theo tiến độ cuộn (`rotation.y` gắn `scrub: 0.6`).
- Marquee dòng chữ lặp (tên sự kiện, ngày) hai hàng chạy ngược chiều.
- Rê chuột làm ánh phản chiếu trên chữ và sản phẩm xê dịch theo con trỏ.

## Đưa 3D vào
- Sản phẩm hoặc một khối hình (cầu, ngôi sao, vòng) bằng kim loại: `metalness: 1`, `roughness: 0.05`, `envMap` HDRI có dải đèn dài kiểu studio để có phản chiếu sắc nét.
- Vật liệu `MeshPhysicalMaterial` có `transmission` cho phần bong bóng và kính; thêm `iridescence` nhẹ cho ánh cầu vồng.
- Hậu cảnh: vài khối chrome trôi lơ lửng ở độ sâu khác nhau, chuyển động chậm; thêm bloom nhẹ và hạt sáng nhỏ. Giữ số khối dưới 8 để máy yếu vẫn mượt.

## Hình minh họa
Khuôn prompt TIẾNG ANH, dán chung cho mọi ảnh: "Y2K futurism 3D render, liquid chrome and translucent plastic, glossy reflections, studio softbox lighting, wide-angle 24mm lens, smooth gradient backdrop in [BRAND COLOR], tiny sparkles and four-point stars, crisp, high key, slightly dreamy bloom".
- Hero: "[PRODUCT] floating at center on a gradient backdrop, surrounded by chrome spheres and a four-point star, strong rim light, reflections of a bright studio, 24mm, no text".
- Cảnh dùng sản phẩm: "Young person wearing or holding [PRODUCT] at night, metallic silver clothing, flash photography, lens flare, slight fisheye, Y2K magazine look, [BRAND COLOR] neon accents".
- Họa tiết, chất liệu nền: "Seamless pattern of brushed chrome, soft iridescent bubbles and tiny stars on pale silver-blue, glossy, top-down, even lighting".

## Ảnh xem trước
"Website hero section screenshot, desktop 16:9, Y2K chrome style for fictional music festival and headphone brand 'NOVA BLOOM', pale silver-blue gradient background, huge wide chrome headline 'SOUND OF TOMORROW', glossy 3D chrome headphones in the center with a four-point star, frosted-glass pill menu (Lineup, Tickets, Shop, Info), a glossy gel button 'Get Tickets', two scrolling marquee lines, no real brand logos."

## Nên tránh
- Chrome giả bằng gradient phẳng nhìn như bảng điều khiển cũ; nếu không có 3D thật thì giảm lượng chrome.
- Chữ nhỏ đặt trên nền gradient ánh kim làm tụt tương phản dưới 4.5:1.
- Bê nguyên thẩm mỹ Windows 98, pixel, 8-bit: đó là retro máy tính, không phải Y2K bóng loáng.
- Quá nhiều hiệu ứng bloom, blur, bong bóng cùng lúc làm nặng máy và mờ chữ.
- Lẫn sang Điện ảnh tối (01) khi nền đen sâu mà thiếu độ bóng và màu kẹo.

## Nguồn tham khảo (tra 17/10/2026)
| Website | Link | Học được gì |
|---|---|---|
| Igloo Inc | https://www.awwwards.com/sites/igloo-inc (site gốc https://www.igloo.inc) | Trang Awwwards ghi "Site of the Day" ngày 23/07/2024; palette hai màu #b6bac5 và #383e4e; thẻ: 3D, cuộn vô hạn, chuyển cảnh. Học: tông bạc lạnh, 3D làm trục kể chuyện. Chưa xem được ảnh thật |
| Lusion v3 | https://www.awwwards.com/sites/lusion-v3 | Trang Awwwards ghi "Site of the Day" ngày 02/10/2023 và "Dev Award"; palette #1a2ffb và #f0f1fa; thẻ: 3D, con trỏ phản ứng, cuộn. Học: xanh điện trên nền sáng lạnh, 3D tương tác |
| Nothing | https://www.nothing.tech | Cửa hàng thiết bị, tên viết thường, giọng vui, ảnh hoặc video lớn kèm một dòng chữ ngắn và liên kết chữ đơn giản. Học: gọn, sản phẩm là trung tâm. Phong cách thị giác cụ thể Cần xác nhận lại |

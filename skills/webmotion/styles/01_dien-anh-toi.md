---
so: 01
ten: Điện ảnh tối
nganh: đồ uống, ô tô, game, rượu mạnh, thiết bị âm thanh cao cấp
tu-khoa: cinematic dark, spotlight product, moody scroll storytelling
---
# 01. Điện ảnh tối

> Gợi ý định hướng, không phải khuôn. Đổi màu theo thương hiệu, pha với style khác nếu hợp sản phẩm.

## Tinh thần
Như ngồi trong rạp khi đèn vừa tắt: nền gần đen, một chùm sáng rơi lên sản phẩm, mọi thứ còn lại lùi vào bóng tối. Người xem thấy mạnh, bí ẩn, đáng khao khát, nên hợp đồ uống, ô tô, game, nơi cảm giác quan trọng hơn thông số.

## Gợi ý màu
| Bảng | Nền | Bề mặt | Chữ | Nhấn | Hợp khi |
|---|---|---|---|---|---|
| Đêm kim loại | #0A0A0C | #17171B | #F2F2F0 | #FF4D2E | Ô tô, xe máy, thiết bị thể thao mạnh |
| Hổ phách | #0B0907 | #1A1410 | #F5EBDD | #D9A441 | Rượu, whisky, cà phê đậm, bia thủ công |
| Xanh điện | #05060F | #0F1228 | #E8ECFF | #3DF2E0 | Game, tai nghe, đồ uống năng lượng |

Chữ trên nền đạt 16.8:1 tới 17.7:1; màu nhấn trên nền đạt từ 6:1 (đủ cho chữ, nút, đường viền). Chữ đặt trên nền nhấn dùng màu #0A0A0C.

## Gợi ý font
| Cặp | Tiêu đề | Nội dung | Ghi chú (tiếng Việt: có/không) |
|---|---|---|---|
| 1 | Barlow Condensed (600, 700), viết hoa | Inter (400, 500) | Cả hai có tiếng Việt; chữ hẹp, cao, hợp ô tô |
| 2 | Unbounded (500) | Be Vietnam Pro (400) | Cả hai có tiếng Việt; hợp game, công nghệ |
| 3 | Anton (400), viết hoa | Manrope (400, 500) | Cả hai có tiếng Việt; Anton chỉ một độ đậm, dành cho tiêu đề rất lớn |

## Bố cục
- Mỗi màn hình một ý: một dòng tiêu đề lớn, một câu mô tả ngắn, một sản phẩm. Phần còn lại là bóng tối.
- Tiêu đề `clamp(3rem, 9vw, 9rem)`, giãn chữ `letter-spacing: 0.02em`, dòng sát `line-height: 0.95` (chỉ khi tiêu đề tiếng Anh không dấu; tiêu đề tiếng Việt dùng `line-height` >= 1.1 để không cắt dấu).
- Sản phẩm đặt lệch tâm một chút (khoảng 60/40), chữ nằm phía còn lại; thỉnh thoảng cho tiêu đề chồng lên sản phẩm bằng `mix-blend-mode`.
- Dải ảnh hoặc video toàn chiều rộng, tỉ lệ rộng 21:9 hoặc 2.39:1, kèm hai thanh đen mỏng trên dưới như khung phim.
- Chi tiết kỹ thuật (số, đơn vị) dạng chữ nhỏ viết hoa dọc mép trang, tạo cảm giác bảng đồng hồ.

## Chuyển động
- Nhịp chậm sang: ease `power3.out` hoặc `expo.out`, thời lượng 1.2 tới 1.8s; không nảy.
- Cảnh chính `pin` một màn hình, `scrub: 0.6`, sản phẩm xoay và phóng to theo cuộn, chữ đổi dòng theo mốc.
- Tiêu đề tách từng chữ hoặc từng dòng, hiện bằng `clipPath` kéo từ dưới lên, `stagger: 0.06`.
- Chuyển cảnh bằng mờ đen (`opacity` của lớp phủ đen) thay vì trượt ngang.
- Lenis giữ cuộn êm, `lerp: 0.08`; tắt chuyển động nặng khi `prefers-reduced-motion`.

## Đưa 3D vào
- Một đèn key ấm hoặc lạnh từ góc 45 độ phía trên, một đèn viền (rim light) phía sau cho đường nét sáng; môi trường gần như tối, chỉ để lại phản chiếu mờ trên sản phẩm.
- Vật liệu bóng: kim loại, kính, sơn xe `MeshPhysicalMaterial` với `clearcoat`, `roughness` thấp; dưới sản phẩm là mặt sàn tối phản chiếu nhẹ.
- Hậu cảnh: sương mỏng (`FogExp2` rất nhẹ), vài hạt bụi sáng trôi chậm, hoặc tia sáng khối; tránh khối hình học sặc sỡ.

## Hình minh họa
Khuôn prompt TIẾNG ANH:
- Hero: `Cinematic low-key product photograph of [PRODUCT] on a dark reflective surface, single hard key light from upper left with a thin [BRAND COLOR] rim light, deep black background, 85mm lens at f/2, shallow depth of field, drifting haze, anamorphic lens flare, 2.39:1 framing, rich contrast, film grain.`
- Cảnh dùng sản phẩm: `Moody night scene of a person using [PRODUCT], lit only by practical lights and one [BRAND COLOR] accent glow, 35mm anamorphic lens, shallow focus, wet street or dark interior, cinematic color grade with teal shadows, subtle film grain, no text.`
- Họa tiết, chất liệu nền: `Abstract dark texture of brushed black metal with soft light streaks and floating dust particles, hint of [BRAND COLOR] glow in one corner, very low key, seamless and tileable feel, no objects.`

## Ảnh xem trước
`Website homepage hero section screenshot, desktop 16:9. Dark cinematic style for a fictional electric sports car brand "Axiom GT": near-black background, thin top menu (Models, Technology, Story, Reserve), huge condensed uppercase headline "Built for the night.", small spec line "0-100 in 2.9s", a glossy dark grey car lit by a single orange rim light on a reflective floor with soft haze, small orange button "Reserve yours", thin letterbox bars. No real brand logos.`

## Nên tránh
- Nền đen thuần #000 kèm chữ trắng thuần: chói và phẳng; dùng đen ngả và trắng ngả.
- Rắc quá nhiều màu nhấn (xanh, tím, cam cùng lúc): lẫn sang style công nghệ neon hoặc Y2K.
- Hiệu ứng phát sáng (glow) tràn mọi nơi: trông rẻ và làm chữ nhòe.
- Ép mọi mục vào bóng tối: cần thở bằng khoảng đen trống, đừng nhồi chữ nhỏ.
- Video hoặc 3D quá nặng làm giật khi cuộn: giảm độ phân giải, nén ảnh, có ảnh tĩnh dự phòng.

## Nguồn tham khảo (tra ngày 17/10/2026)
| Website | Link | Học được gì |
|---|---|---|
| Lusion | https://lusion.co/ | Nền đen, trang tải có thanh tiến trình tối giản, tiêu đề trang ghi "Award Winning 3D and Interactive Web Studio". Đạt Site of the Day ngày 02/10/2023 (đã đọc ở https://www.awwwards.com/sites/lusion-v3). Cảnh WebGL toàn trang chưa chụp được: Cần xác nhận lại |
| Lamborghini | https://www.lamborghini.com/en-en | Ảnh xe toàn khung hình có nhòe chuyển động, lớp phủ tối phía trên, menu chữ hẹp viết hoa, logo nhỏ ở giữa; có công tắc "Allow animations" cho người cần giảm chuyển động |
| Artificial Garage | https://artificial-garage.com/ | Ô tô, đạt Site of the Day ngày 01/05/2024 (đã đọc ở https://www.awwwards.com/sites/artificial-garage). Phối màu, font cụ thể: Cần xác nhận lại |

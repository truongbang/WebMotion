---
so: 04
ten: Pop khối màu neo-brutalism
nganh: app, đồ ăn vặt, startup, công cụ cho nhà sáng tạo, sự kiện trẻ
tu-khoa: neo-brutalism, flat color blocks, hard shadow
---
# 04. Pop khối màu neo-brutalism

> Gợi ý định hướng, không phải khuôn. Đổi màu theo thương hiệu, pha với style khác nếu hợp sản phẩm.

## Tinh thần
Như một tấm sticker khổ lớn dán lên trang: màu phẳng chói, viền đen dày, bóng đổ cứng không nhòe, mọi thứ như đang la lên "nhìn tôi". Người xem thấy vui, thẳng thắn, trẻ, nên hợp app, đồ ăn vặt, startup cần nổi bật ngay giây đầu.

## Gợi ý màu
| Bảng | Nền | Bề mặt | Chữ | Nhấn | Hợp khi |
|---|---|---|---|---|---|
| Kem và hồng kẹo | #FFF4D6 | #FFFFFF | #111111 | #FF4F81 (chữ đen trên nền nhấn, 6.0:1) | Đồ ăn vặt, trà sữa, app mua sắm |
| Chanh và tím | #E9FF70 | #FFFFFF | #111111 | #6A3DFF (chữ trắng trên nền nhấn, 5.6:1) | App, startup, công cụ sáng tạo |
| Xanh trời và cam | #CFE8FF | #FFFFFF | #0D0D0D | #FF6B1A (chữ đen trên nền nhấn, 6.6:1) | Thiết bị, đồ chơi công nghệ, sự kiện |

Chữ trên nền đạt 15.4:1 tới 17.2:1. Hồng #FF4F81 và cam #FF6B1A chỉ dùng làm nền khối, không dùng làm màu chữ trên nền sáng (dưới 3:1). Thêm 1 tới 2 màu phụ như vàng #FFD23F hoặc xanh bạc hà #7CE3B0 (chữ đen trên cả hai đạt từ 12:1).

## Gợi ý font
| Cặp | Tiêu đề | Nội dung | Ghi chú (tiếng Việt: có/không) |
|---|---|---|---|
| 1 | Bricolage Grotesque (800) | Space Grotesk (400, 500) | Có tiếng Việt cả hai; Bricolage đậm, hơi lập dị, đúng chất pop |
| 2 | Anton (400), viết hoa | Lexend (400) | Có tiếng Việt cả hai; Anton chỉ một độ đậm |
| 3 | Archivo (800, 900) | Space Mono (400) cho nhãn | Có tiếng Việt cả hai |

## Bố cục
- Thẻ và nút có viền đen 3px, bóng đổ cứng lệch 6px 6px không nhòe (`box-shadow: 6px 6px 0 #111`), góc bo từ 0 tới 12px.
- Khối màu phẳng ghép như xếp gạch; mỗi mục một màu nền khác nhau, ngăn bằng đường đen dày.
- Tiêu đề `clamp(2.75rem, 8vw, 8rem)`, đậm, dòng sát `line-height: 0.92` (chỉ khi tiêu đề tiếng Anh không dấu; tiêu đề tiếng Việt dùng `line-height` >= 1.1 để không cắt dấu), có thể kẹp chữ in đậm vào khung màu hoặc gạch dưới nguệch ngoạc.
- Nhãn tròn (sticker), sao nhiều cánh, dải chữ chạy ngang (marquee) làm đường phân cách giữa các mục.
- Nền có thể rắc lưới ô vuông mờ hoặc chấm bi; sản phẩm được "dán" nghiêng 3 tới 6 độ như sticker.

## Chuyển động
- Nhịp nhanh nảy: ease `back.out(1.7)` hoặc `elastic.out(1, 0.5)`, 0.4 tới 0.7s, `stagger: 0.06`.
- Thẻ rơi vào chỗ: `from` `y: -60`, `rotate: -6`, kết thúc hơi nảy; nút nhấn lún xuống (`x: 6, y: 6`, bóng mất đi) khi hover và click.
- Dải chữ chạy vô tận bằng `gsap.to(..., { xPercent: -50, repeat: -1, ease: "none" })`, tốc độ đẩy nhanh khi người xem cuộn.
- Sticker xoay và đổi kích thước theo cuộn bằng `scrub: 0.6`; dùng `Flip` cho chuyển bố cục thẻ.
- Con trỏ tùy biến dạng khối màu có viền, chỉ trên thiết bị có chuột; tắt khi `prefers-reduced-motion`.

## Đưa 3D vào
- Sản phẩm 3D tô màu phẳng bằng `MeshToonMaterial` hoặc shader hai bậc sáng tối, kèm đường viền đen (outline) để khớp style viền dày.
- Ánh sáng đơn giản từ một hướng, bóng cứng; bóng sàn là hình elip đen phẳng thay vì bóng mềm.
- Hậu cảnh: khối cầu, hình sao, lon nhỏ trôi xoay lệch nhịp, đều tô màu phẳng; sản phẩm "nhảy" nhẹ theo cuộn như đồ chơi.

## Hình minh họa
Khuôn prompt TIẾNG ANH:
- Hero: `Playful pop product shot of [PRODUCT] on a flat solid [BRAND COLOR] background, thick black outline illustration feel, hard offset black drop shadow, bright flat studio lighting, 50mm lens, sticker-like star burst shapes around it, bold graphic composition, high saturation.`
- Cảnh dùng sản phẩm: `Energetic lifestyle photo of friends enjoying [PRODUCT] against a flat colored wall in [BRAND COLOR] and yellow, direct on-camera flash, 35mm lens, hard shadows, cut-out sticker graphics overlaid, zine collage style.`
- Họa tiết, chất liệu nền: `Seamless flat pattern of chunky stars, circles and squiggles in [BRAND COLOR], yellow, mint and black on cream, thick outlines, no gradients, no shadows, sticker sheet look.`

## Ảnh xem trước
`Website homepage hero section screenshot, desktop 16:9. Neo-brutalism pop style for a fictional snack brand "Chompy": cream background with faint grid, thick black borders and hard offset shadows, top menu in bordered pill buttons (Flavors, Where to buy, About), giant heavy headline "Crunch loud.", a pink bag of crisps tilted like a sticker with yellow star bursts, a lilac bordered button "Grab a bag", a scrolling marquee strip at the bottom. No real brand logos.`

## Nên tránh
- Bóng nhòe, gradient, kính mờ: phá chất phẳng, lẫn sang style công nghệ.
- Viền mảnh 1px hoặc màu pastel nhạt: trông yếu, không còn là neo-brutalism.
- Tô màu chữ bằng hồng, cam trên nền sáng: không đạt tương phản; để chữ đen, màu cho khối.
- Dùng cho ngân hàng, y tế, tài chính: giọng quá cợt nhả, mất tin cậy.
- Lạm dụng mọi hiệu ứng nảy cùng lúc: người xem chóng mặt, bảng hiệu ứng nên có điểm nghỉ.

## Nguồn tham khảo (tra ngày 17/10/2026)
| Website | Link | Học được gì |
|---|---|---|
| Neobrutalism.dev | https://www.neobrutalism.dev/ | Đúng chuẩn thư viện: nền xanh nhạt có lưới ô vuông, viền đen dày, bóng đổ cứng lệch, nút xanh dương chữ đen, huy hiệu vàng "NEW", ngôi sao nhiều cánh xanh lá làm họa tiết, tiêu đề đậm có một từ tô xanh lá viền đen |
| Byooooob | https://www.byooooob.com/ | Đạt Site of the Day ngày 31/01/2025 (đã đọc ở https://www.awwwards.com/sites/byooooob), trang hiển thị huy hiệu "Site of the Day". Nền lưới ô mờ, nút bo tròn có bóng đen cứng, sticker thẻ nghiêng màu vàng, tím, hồng, hình sao cam, tiêu đề chữ đậm hẹp |

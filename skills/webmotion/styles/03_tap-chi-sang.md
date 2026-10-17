---
so: 03
ten: Tạp chí sang, chữ có chân
nganh: mỹ phẩm, nước hoa, trang sức, khách sạn, thời trang cao cấp
tu-khoa: luxury editorial, serif magazine, quiet luxury
---
# 03. Tạp chí sang, chữ có chân

> Gợi ý định hướng, không phải khuôn. Đổi màu theo thương hiệu, pha với style khác nếu hợp sản phẩm.

## Tinh thần
Như lật trang một tạp chí thời trang dày giấy: chữ có chân thanh lịch, ảnh lớn thở rộng, câu chữ ít mà chọn lọc. Người xem thấy tinh tế, hiếm, đáng giữ lại, nên hợp mỹ phẩm, trang sức, khách sạn nơi cảm giác sang quan trọng hơn lời chào hàng.

## Gợi ý màu
| Bảng | Nền | Bề mặt | Chữ | Nhấn | Hợp khi |
|---|---|---|---|---|---|
| Kem và mực | #F6F1E9 | #EBE3D6 | #1C1917 | #7F5C33 | Mỹ phẩm, khách sạn, nước hoa |
| Đen ngọc trai | #0F0E0D | #1B1917 | #F3EEE6 | #C9A66B | Trang sức, đồng hồ, nước hoa đậm |
| Hồng phấn, đỏ rượu | #F3E6E1 | #FFFFFF | #2A1215 | #6E1423 | Son, skincare, thời trang nữ |

Chữ trên nền đạt 14.4:1 tới 16.7:1; màu nhấn trên nền đạt từ 5.3:1. Dùng vàng đồng, đỏ rượu như đường kẻ, chữ nhỏ viết hoa, không phủ mảng lớn.

## Gợi ý font
| Cặp | Tiêu đề | Nội dung | Ghi chú (tiếng Việt: có/không) |
|---|---|---|---|
| 1 | Cormorant Garamond (400, 500, nghiêng) | Epilogue (400) | Cả hai có tiếng Việt; Cormorant rất mảnh, dùng từ 40px trở lên |
| 2 | Noto Serif Display (400) | Chivo (300, 400) | Có tiếng Việt cả hai; nét đậm tương phản cao, hợp tiêu đề cực lớn |
| 3 | Playfair Display (400, 700) | Source Serif 4 (400) | Có tiếng Việt cả hai; một bộ toàn chữ có chân, đậm chất báo |

## Bố cục
- Lưới không đối xứng kiểu tạp chí: ảnh lớn chiếm 7 tới 8 cột, chữ chiếm 3 tới 4 cột, lệch lên hoặc xuống so với ảnh.
- Tiêu đề `clamp(2.75rem, 7vw, 7rem)` chữ thường hoặc viết hoa giãn rộng, kèm một từ in nghiêng làm điểm nhấn ("Rituals of *joy*").
- Khoảng trắng cực rộng, padding mục `clamp(5rem, 12vw, 11rem)`; mỗi mục chỉ một ảnh và vài dòng chữ.
- Chi tiết nhỏ kiểu tạp chí: số trang, tên mục, chú thích ảnh, đường kẻ mảnh, chữ cái đầu đoạn lớn (drop cap).
- Ảnh sản phẩm có thể cắt sát, lấy nét cực cận chất liệu; thanh menu mảnh, logo giữa trang.

## Chuyển động
- Nhịp chậm, trang nhã: ease `power2.inOut` hoặc `sine.out`, 1.2 tới 1.6s, không bao giờ nảy.
- Ảnh hiện bằng `clipPath` kéo ngang kèm `scale` 1.15 về 1 (trượt nhẹ vào khung), `scrub: 0.6`.
- Tiêu đề hiện từng dòng, che bằng khung `overflow: hidden`, `stagger: 0.12`.
- Parallax rất nhẹ (`yPercent` từ -8 tới 8) giữa ảnh và chữ; chuyển cảnh bằng mờ dần, không trượt mạnh.
- Lenis `lerp: 0.07` để cuộn như lật trang; tắt parallax khi `prefers-reduced-motion`.

## Đưa 3D vào
- Sản phẩm nhỏ sang (lọ nước hoa, nhẫn, hộp son) đặt giữa khung, xoay chậm theo cuộn, dừng ở các góc đẹp có chú thích tạp chí.
- Ánh sáng studio mềm: đèn key lớn khuếch tán, đèn viền vàng ấm; vật liệu kính, kim loại đánh bóng, vỏ nhám có `transmission`, `iridescence` rất nhẹ.
- Hậu cảnh 3D tối giản: gợn lụa, hạt phấn sáng trôi rất chậm, hoặc bóng cây in lên tường; không khối hình học nổi.

## Hình minh họa
Khuôn prompt TIẾNG ANH:
- Hero: `Luxury editorial still life of [PRODUCT] on a warm cream marble surface, soft diffused window light from the left, long gentle shadow, 100mm macro lens at f/4, rich tonal range, refined [BRAND COLOR] accent in props only, high-end fashion magazine look, generous negative space.`
- Cảnh dùng sản phẩm: `Intimate editorial photograph of a model's hands holding [PRODUCT], soft natural light, 85mm lens, shallow depth of field, neutral cream and deep brown palette with a [BRAND COLOR] accent, film-like grain, understated and elegant, no visible faces.`
- Họa tiết, chất liệu nền: `Close-up texture of crumpled cream silk with soft folds and a faint [BRAND COLOR] gradient in the shadows, matte, shallow depth of field, calm luxury mood, no objects, no text.`

## Ảnh xem trước
`Website homepage hero section screenshot, desktop 16:9. Quiet luxury editorial style for a fictional perfume house "Maison Velline": warm cream background, centered thin serif logo and a slim top menu (Fragrances, Atelier, Journal, Stores), a huge elegant serif headline "The scent of stillness." with one word in italics, a glass perfume bottle with a gold cap on cream marble at right, small caps captions, hairline rules. No real brand logos.`

## Nên tránh
- Chữ có chân mảnh cỡ nhỏ dưới 18px làm đoạn văn: khó đọc, nhất là tiếng Việt có dấu.
- Vàng kim loại phủ nền, gradient vàng, họa tiết hoa văn rườm rà: trông rẻ, lẫn sang style khuyến mãi.
- Nút to, đỏ, "MUA NGAY" nháy: phá không khí; dùng nút mảnh viền hoặc liên kết có gạch chân.
- Nhồi nhiều sản phẩm một màn hình: sang ở chỗ ít, hãy để một món một mục.
- Ảnh stock ngẫu nhiên khác ánh sáng, khác tông: tạp chí sang cần đồng bộ ảnh tuyệt đối.

## Nguồn tham khảo (tra ngày 17/10/2026)
| Website | Link | Học được gì |
|---|---|---|
| Aman | https://www.aman.com/ | Nền kem, logo chữ thưa ở giữa, menu mảnh, tiêu đề "RITUALS of JOY" chữ có chân viết hoa giãn rộng kèm từ in nghiêng, ảnh toàn khung hình |
| Kinfolk | https://www.kinfolk.com/ | Nền trắng, logo và tiêu đề chữ có chân viết hoa, bìa tạp chí đặt giữa rất nhiều khoảng trắng, liên kết mảnh "Buy" và "Read" ngăn bằng một vạch đứng, chữ không chân cho phần phụ |
| Byredo | https://www.byredo.com/eu_en | Ảnh hộp mẫu thử nước hoa toàn màn hình, logo chữ lớn ở giữa, menu và giỏ hàng chữ nhỏ viết hoa ở hai góc, thanh điều hướng chấm dọc bên phải |

Ghi chú: chưa thấy giải thưởng thiết kế nào ghi trên trang của ba site này. Font cụ thể của Aman, Kinfolk, Byredo: Cần xác nhận lại.

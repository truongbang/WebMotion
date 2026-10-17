---
so: 06
ten: Hữu cơ tự nhiên
nganh: nông sản, trà, mỹ phẩm thiên nhiên, thực phẩm sạch, nến và tinh dầu
tu-khoa: organic natural, earthy botanical, soft handmade
---
# 06. Hữu cơ tự nhiên

> Gợi ý định hướng, không phải khuôn. Đổi màu theo thương hiệu, pha với style khác nếu hợp sản phẩm.

## Tinh thần
Như bước vào vườn lúc sáng sớm: màu rêu, đất, kem; chất liệu giấy, vải, lá; hình khối mềm không góc cạnh. Người xem thấy yên, thật, thuộc về đất, nên hợp nông sản, trà, mỹ phẩm thiên nhiên nơi câu chuyện nguồn gốc là điểm bán.

## Gợi ý màu
| Bảng | Nền | Bề mặt | Chữ | Nhấn | Hợp khi |
|---|---|---|---|---|---|
| Rêu và đất | #F2EEE3 | #E6E0CF | #25301F | #4F6B3A | Nông sản, thực phẩm sạch |
| Matcha kem | #E9EDDC | #FFFFFF | #1F2A1B | #4A6A28 | Trà, đồ uống thảo mộc |
| Đất nung | #F4EBDD | #EADBC4 | #3A2A1D | #9A4F2B | Gốm, nến, mỹ phẩm thiên nhiên |

Chữ trên nền đạt 11.6:1 tới 12.5:1; màu nhấn trên nền đạt từ 5:1 (nền sáng, chữ trắng trên nền nhấn đạt từ 5.9:1). Tránh xanh lá neon, dùng xanh có pha xám hoặc vàng.

## Gợi ý font
| Cặp | Tiêu đề | Nội dung | Ghi chú (tiếng Việt: có/không) |
|---|---|---|---|
| 1 | Alegreya (500, 700) | Nunito (400) | Có tiếng Việt cả hai; Alegreya nét tay, ấm |
| 2 | Spectral (400, nghiêng) | Quicksand (500) | Có tiếng Việt cả hai; nhẹ, thanh |
| 3 | Playpen Sans (500) cho tiêu đề ngắn | Literata (400) | Có tiếng Việt cả hai; Playpen như viết tay, dùng ít |

## Bố cục
- Hình khối bo mềm: ảnh trong khung hình vòm, hình giọt nước, hình lá; thẻ bo góc 24 tới 40px.
- Đường cong chia mục thay cho đường thẳng (SVG sóng hoặc đồi), chồng nhiều lớp màu đất.
- Tiêu đề `clamp(2.5rem, 6vw, 5.5rem)` chữ thường, nặng vừa phải, xen một từ in nghiêng; đoạn văn rộng, dòng thoáng `line-height: 1.7`.
- Ảnh thật là chủ lực: tay người, bàn gỗ, lá, hạt; chú thích nguồn gốc (vùng trồng, ngày thu hoạch) dạng nhãn nhỏ.
- Họa tiết lá, cành vẽ nét mảnh làm trang trí góc, không chiếm chỗ của chữ.

## Chuyển động
- Nhịp chậm, êm như gió: ease `sine.inOut` hoặc `power1.out`, 1 tới 1.6s, không nảy.
- Hình hữu cơ nở dần (`scale` từ 0.85, `borderRadius` đổi hình) theo `scrub: 0.6`; lá đung đưa vô tận bằng `rotate` biên độ 2 tới 4 độ.
- Ảnh và chữ hiện bằng fade kèm trượt 20px lên, `stagger: 0.12`; ảnh nền parallax rất nhẹ.
- Đường cong phân mục "trôi" chậm ngược chiều cuộn (`yPercent`), tạo cảm giác đồi lăn.
- Cuộn êm bằng Lenis `lerp: 0.07`; tắt toàn bộ đung đưa khi `prefers-reduced-motion`.

## Đưa 3D vào
- Sản phẩm (lọ, hộp trà, chai) trong ánh sáng ban mai: đèn key vàng ấm xiên, đèn fill xanh nhạt, bóng mềm dài.
- Vật liệu có chất: giấy kraft, gốm men nhám, thủy tinh mờ (`transmission`, `roughness` 0.2 tới 0.35), nút gỗ; không kim loại bóng như gương.
- Hậu cảnh 3D: lá, cánh hoa, hạt phấn trôi chậm (`InstancedMesh` nhẹ), bóng lá in lên tường; có thể đặt sản phẩm trên mô hình đá cuội hoặc gỗ.

## Hình minh họa
Khuôn prompt TIẾNG ANH:
- Hero: `Natural organic product photograph of [PRODUCT] on a rough linen cloth beside fresh leaves and wooden textures, soft morning window light with dappled leaf shadows, 85mm lens at f/2.8, earthy moss green and cream palette with [BRAND COLOR] accent, tactile and handmade feel, calm and airy.`
- Cảnh dùng sản phẩm: `Candid lifestyle photograph of hands using [PRODUCT] on a sunlit wooden table in a garden kitchen, 50mm lens, golden hour light, linen, clay and herbs in the background, warm earthy tones with a [BRAND COLOR] accent, soft natural grain.`
- Họa tiết, chất liệu nền: `Seamless texture of handmade cotton paper with visible fibers and pressed leaf silhouettes in muted moss and terracotta, soft [BRAND COLOR] watercolor wash, matte, low contrast, no text.`

## Ảnh xem trước
`Website homepage hero section screenshot, desktop 16:9. Organic natural style for a fictional loose-leaf tea brand "Mossleaf Tea": warm cream background, soft curved hill dividers in moss green, slim top menu (Teas, Origin, Ritual, Journal), large soft serif headline "Grown slowly, poured gently.", a ceramic tea tin and loose leaves on linen with dappled light, arch-shaped photo frame, rounded green button "Shop teas". No real brand logos.`

## Nên tránh
- Xanh lá bão hòa, chữ "ECO" "BIO" kèm biểu tượng lá sáo rỗng: trông như quảng cáo xanh giả (greenwashing).
- Đường nét cứng, góc vuông, đen đậm: mất chất mềm, lẫn sang style tối giản Thụy Sĩ.
- Ảnh stock rau củ bóng loáng tách nền trắng: trái với chất thật, thô mộc.
- Font viết tay cho cả đoạn văn: khó đọc; chỉ dùng cho một tiêu đề hoặc lời ghi chú.
- Hiệu ứng nhanh gắt, nảy: phá không khí yên.

## Nguồn tham khảo (tra ngày 17/10/2026)
| Website | Link | Học được gì |
|---|---|---|
| Truekind Skincare | https://truekindskincare.com/ | Đạt Site of the Day ngày 29/04/2025 (đã đọc ở https://www.awwwards.com/sites/truekind-skincare); mô tả: sản phẩm "kind to skin and the planet". Hero là video cận cảnh da toàn màn hình, logo chữ nhỏ, menu chữ viết hoa nhỏ, nút giỏ hàng bo tròn trắng |
| Weleda | https://www.weleda.com/international | Ảnh bàn tay nâng hoa dại, tông xanh lục và tím tự nhiên, chữ không chân viết hoa giãn rộng, đường kẻ mảnh, nút xanh lục đậm |
| Herbivore Botanicals | https://www.herbivorebotanicals.com/ | Mã nguồn có dùng Lenis (cuộn mượt) và GSAP, font Matter và Inter. Bố cục, màu: Cần xác nhận lại (chưa chụp được màn hình) |

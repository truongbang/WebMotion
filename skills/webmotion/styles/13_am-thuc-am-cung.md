---
so: 13
ten: Ẩm thực ấm cúng
nganh: Nhà hàng, tiệm bánh, quán cà phê, đặc sản, thực phẩm thủ công
tu-khoa: warm bakery, rustic restaurant, artisan food
---
# 13. Ẩm thực ấm cúng

> Gợi ý định hướng, không phải khuôn. Đổi màu theo thương hiệu, pha với style khác nếu hợp sản phẩm.

## Tinh thần
Như mở cửa tiệm bánh lúc sáng sớm: mùi bột nướng, đèn vàng, bàn gỗ, người làm bánh chào bằng nụ cười. Người xem thấy đói và thấy được chào đón. Hợp nhà hàng, tiệm bánh vì thứ bán là cảm giác ngồi xuống và ăn.

## Gợi ý màu
| Bảng | Nền | Bề mặt | Chữ | Nhấn | Hợp khi |
|---|---|---|---|---|---|
| Bột mì và cà chua | #FBF3E4 | #FFFFFF | #3B2418 | #B8341F | Tiệm bánh, nhà hàng Ý, pizza |
| Gỗ nướng | #2A1B14 | #3A261C | #F7ECDD | #E0A458 | Nhà hàng buổi tối, quán rượu, cà phê |
| Ô liu và kem | #F5EFDD | #FFFDF6 | #2E2A1A | #5C6B25 | Món địa trung hải, salad, đồ thủ công |

Chữ trên nền từ 12:1 trở lên; chữ trắng trên nút đỏ cà chua đạt 5.9:1. Tông ấm: tránh xám lạnh và trắng tinh.

## Gợi ý font
| Cặp | Tiêu đề | Nội dung | Ghi chú (tiếng Việt: có/không) |
|---|---|---|---|
| 1 | Playfair Display (600, 700) | Lora (400) | Có tiếng Việt cả hai, cổ điển ấm |
| 2 | Vollkorn (600) kèm Amatic SC (700) cho nhãn viết tay | Nunito (400) | Có tiếng Việt cả ba |
| 3 | Gelasio (600) | Bitter (400) | Có tiếng Việt cả hai, dáng chắc như bảng thực đơn |

## Bố cục
- Ảnh món ăn cận cảnh chiếm nửa màn hình, xen khối chữ như trang thực đơn in; viền kép mảnh hoặc ô thực đơn có góc cắt.
- Tiêu đề `clamp(2.5rem, 6vw, 5.5rem)` serif đậm vừa, có thể kèm một từ nghiêng; chữ "viết tay" chỉ dùng cho ghi chú nhỏ (Món của ngày, Mới ra lò).
- Thực đơn dạng danh sách có đường chấm nối tên món tới giá, cột tên món trái, giá phải.
- Khu vực "Câu chuyện của tiệm": ảnh người làm bánh, tay nhào bột, vài dòng giọng văn ấm.
- Cố định nút Đặt bàn hoặc Đặt bánh, kèm giờ mở cửa và địa chỉ rõ.

## Chuyển động
- Nhịp ấm và thong thả: ease `power2.out`, 0.8 tới 1.1s, hơi nảy rất nhẹ (`back.out(1.2)`) với con dấu, nhãn.
- Món ăn trồi lên từ dưới, `stagger: 0.12`, kèm hơi nước hoặc khói mờ (ảnh PNG) bay chậm.
- ScrollTrigger `scrub: 0.6`: chiếc bánh hoặc đĩa xoay nhẹ khi cuộn qua từng bước (nguyên liệu, nướng, thưởng thức).
- Thực đơn: từng dòng hiện lần lượt, đường chấm kéo dài từ tên tới giá.
- Hover thẻ món: nghiêng 1 độ, ảnh phóng nhẹ.

## Đưa 3D vào
- Món ăn hoặc bánh đặt trên đĩa 3D xoay chậm (turntable), ánh sáng ấm 3000K từ phía trên cạnh, bóng mềm; vật liệu có độ nhám thật (vỏ bánh, sốt bóng).
- Vật liệu nền: bàn gỗ, vải lanh; hắt môi trường HDRI bếp ấm.
- Hậu cảnh 3D: bột mì lơ lửng, hơi nước, vài hạt vụn bánh; tránh khối hình học lạnh.

## Hình minh họa
Khuôn prompt TIẾNG ANH:
- Hero: `Warm rustic food photograph of [PRODUCT] on a wooden table with linen napkin, soft window light from the side, 50mm lens, shallow depth of field, steam rising, flour dust in the air, warm cream and terracotta tones with [BRAND COLOR] accent, cozy and appetizing, slight imperfections, no plastic look.`
- Cảnh dùng sản phẩm: `Candid photo of friends sharing [PRODUCT] at a small cafe table, golden evening light, 35mm lens, warm color grade, shallow depth of field, hands reaching for food, authentic and cozy mood, [BRAND COLOR] in the tableware.`
- Họa tiết, chất liệu nền: `Close-up texture of dusted flour on a rustic wooden board with soft side light, warm cream and brown palette with a hint of [BRAND COLOR], 85mm macro lens, shallow depth of field, seamless crop.`

## Ảnh xem trước
`Website homepage hero section screenshot, desktop 16:9. Warm cozy bakery style for a fictional bakery brand "Hearth and Crumb": cream background with warm wooden texture, elegant serif headline "Baked at Dawn.", menu (Menu, Our Story, Order, Visit), a large close-up photo of a golden sourdough loaf on a linen cloth with steam, small handwritten label "Fresh today", terracotta red button "Order Now". No real brand logos.`

## Nên tránh
- Ảnh stock món ăn sáng bóng như quảng cáo fast food: mất cảm giác thủ công.
- Nền trắng lạnh hoặc xám: món ăn nhìn nhạt, lẫn sang style công nghệ.
- Font viết tay cho cả đoạn: khó đọc, đặc biệt với dấu tiếng Việt.
- Quá nhiều họa tiết rườm rà (nĩa, thìa, mũ đầu bếp): rẻ tiền.
- Giá, thành phần, dị ứng ghi chung chung hoặc bịa: mọi thông tin món phải lấy từ chủ quán.

## Nguồn tham khảo (tra ngày 17/10/2026)
| Website | Link | Học được gì |
|---|---|---|
| Tartine | https://www.tartinebakery.com | Tiêu đề viết hoa, giọng thương hiệu ấm và kín đáo ("Rise each day. Warm every table."), khối ảnh người làm bánh xen chữ, lối vào theo địa điểm. Màu, font: Cần xác nhận lại |
| Eataly | https://www.eataly.com | Ô danh mục ảnh vuông kèm nhãn viết hoa, thẻ sản phẩm có huy hiệu (Best Seller...), khối đặt bàn nổi bật; giọng văn nhấn di sản. Màu, font: Cần xác nhận lại |

Ghi chú: mô tả suy ra từ nội dung văn bản trang. Chỉ ghi 2 link đã kiểm; chưa thấy giải thưởng thiết kế nào ghi trên trang nguồn.

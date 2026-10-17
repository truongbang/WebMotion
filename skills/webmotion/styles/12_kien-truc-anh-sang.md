---
so: 12
ten: Kiến trúc ánh sáng
nganh: Bất động sản, resort, khách sạn, nội thất cao cấp, văn phòng thiết kế
tu-khoa: architectural light, luxury resort, golden hour
---
# 12. Kiến trúc ánh sáng

> Gợi ý định hướng, không phải khuôn. Đổi màu theo thương hiệu, pha với style khác nếu hợp sản phẩm.

## Tinh thần
Như đứng trong một tòa nhà lúc nắng xiên qua khe cửa: ánh sáng, bóng đổ và vật liệu là nhân vật chính, chữ chỉ thì thầm. Người xem hình dung mình đang sống hoặc nghỉ ở đó. Hợp bất động sản, resort vì thứ bán là không gian và cảm giác.

## Gợi ý màu
| Bảng | Nền | Bề mặt | Chữ | Nhấn | Hợp khi |
|---|---|---|---|---|---|
| Nắng sớm | #F6F1E9 | #FFFFFF | #2A2622 | #B8864B | Biệt thự, căn hộ cao cấp |
| Hoàng hôn | #1B1B22 | #26262F | #F4EFE8 | #E8A55B | Resort, khách sạn, bar rooftop |
| Bê tông và trời | #E8EAEA | #F8F9F9 | #1F2426 | #2F6B7A | Văn phòng, kiến trúc hiện đại |

Chữ trên nền từ 13:1 trở lên. Nhấn #B8864B (bảng 1) chỉ dùng cho đường kẻ, biểu tượng, chữ lớn; không dùng cho chữ thân bài.

## Gợi ý font
| Cặp | Tiêu đề | Nội dung | Ghi chú (tiếng Việt: có/không) |
|---|---|---|---|
| 1 | Prata (400) | Manrope (400, 500) | Có tiếng Việt cả hai, serif cao, tương phản nét mạnh; khác Cormorant của thẻ 03 |
| 2 | Fraunces (300, 400) | Be Vietnam Pro (300, 400) | Có tiếng Việt cả hai, Fraunces cho dáng mềm ấm |
| 3 | Bricolage Grotesque (300, 400) | Public Sans (400) | Có tiếng Việt cả hai, hướng hiện đại tối giản |

Tiêu đề dùng nét mảnh (light), `letter-spacing` nhẹ, nhãn nhỏ viết hoa cách chữ rộng 0.2em.

## Bố cục
- Ảnh toàn khung (full-bleed) chiếm phần lớn màn hình, chữ nhỏ đè ở góc; mỗi màn hình một ý.
- Tiêu đề `clamp(2.5rem, 6.5vw, 6rem)`, nét mảnh, ngắt dòng có chủ ý; khoảng trắng rất rộng (padding dọc 10 tới 14vh).
- Lưới bất đối xứng: ảnh dọc cao lệch trái, ảnh ngang nhỏ lệch phải, chữ dùng cột hẹp.
- Thanh điều hướng tối giản (logo, 3 mục, nút Liên hệ), gần như trong suốt trên ảnh.
- Thông số (diện tích, số phòng, hướng) ghi ở hàng chữ nhỏ viết hoa, không dùng bảng nặng.

## Chuyển động
- Nhịp chậm, trôi: ease `power2.inOut` hoặc `expo.out`, 1.2 tới 1.8s.
- Ảnh phóng nhẹ 1.1 về 1.0 hoặc trượt parallax `yPercent` -10 tới 10 với `scrub: 1` (cảm giác máy quay lia chậm).
- Mở ảnh bằng mặt nạ clip-path chạy từ dưới lên khi vào khung, `stagger: 0.2` giữa ảnh và chữ.
- Pin một cảnh "ngày chuyển đêm": cuộn để màu nền, ánh sáng 3D và ảnh đổi dần từ sáng sang hoàng hôn.
- Hover ảnh: phóng 1.04 trong 1.2s, hiện chú thích nhỏ.

## Đưa 3D vào
- Mô hình công trình thu nhỏ trên bục: một đèn nắng định hướng (DirectionalLight) có shadow mềm, mặt trời di chuyển theo cuộn để bóng quét qua sàn.
- Vật liệu: bê tông nhám, gỗ, kính trong; hắt môi trường từ HDRI giờ vàng.
- Hậu cảnh 3D: vệt sáng (god rays) mờ, bụi li ti trong nắng, độ mờ thấp; không hạt neon.

## Hình minh họa
Khuôn prompt TIẾNG ANH:
- Hero: `Architectural photograph of [PRODUCT] (a modern villa or resort building) at golden hour, long raking sunlight casting soft shadows on textured concrete and timber, 24mm tilt-shift lens, symmetrical composition, warm cream and sand tones with [BRAND COLOR] accent, calm and spacious, no people.`
- Cảnh dùng sản phẩm: `Interior architectural photo of a sunlit living space with floor-to-ceiling windows, light beams across the floor, a single person reading, 35mm lens, warm natural light, matte materials, neutral palette with a [BRAND COLOR] accent object.`
- Họa tiết, chất liệu nền: `Close-up of light and shadow falling across a plastered wall with fine texture, soft gradient from warm cream to pale gold, 85mm lens, minimal, abstract, with a hint of [BRAND COLOR].`

## Ảnh xem trước
`Website homepage hero section screenshot, desktop 16:9. Architectural light style for a fictional resort brand "Solenne Bay": full-bleed photo of a minimalist beachfront villa at golden hour with long shadows, thin elegant serif headline "Live in the Light.", tiny uppercase menu (Stay, Dine, Wellness, Reserve) over the image, a slim outlined button "Reserve", lots of empty space, cream and warm gold palette. No real brand logos.`

## Nên tránh
- Ảnh dựng 3D bóng loáng, màu bão hòa quá mức: mất sự sang trọng, giống quảng cáo dự án rẻ tiền.
- Chữ lớn đè lên ảnh sáng không có lớp nền mờ: tương phản thấp.
- Nhồi nhiều nút "Đăng ký ngay", đồng hồ đếm ngược: phá không khí yên tĩnh.
- Font đậm to: lẫn sang style tạp chí hay thể thao.
- Hiệu ứng nảy, chuyển cảnh nhanh: đi ngược nhịp chậm của kiến trúc.

## Nguồn tham khảo (tra ngày 17/10/2026)
| Website | Link | Học được gì |
|---|---|---|
| Aman | https://www.aman.com | Thẻ ảnh lớn kèm tiêu đề, một dòng mô tả và liên kết "Discover more", ảnh ánh sáng ấm (đất nung, hoàng hôn), nhãn viết hoa. Khoảng trắng, font: Cần xác nhận lại |
| Bürgenstock Resort | https://burgenstockresort.com | Ảnh bìa toàn khung, khẩu hiệu ngắn, thanh tiện ích (tàu leo núi, webcam), logo công nhận Forbes Travel Guide và Michelin Keys ở chân trang (chỉ thấy logo, chưa xác minh nội dung giải) |
| Zaha Hadid Architects | https://www.zha.com | Tiêu đề lớn, khối video, lưới lĩnh vực chuyên môn, ảnh dự án kèm ghi công nhiếp ảnh gia. Màu, font: Cần xác nhận lại |

Ghi chú: mô tả suy ra từ nội dung văn bản trang. Chưa xác nhận được giải thưởng thiết kế web nào.

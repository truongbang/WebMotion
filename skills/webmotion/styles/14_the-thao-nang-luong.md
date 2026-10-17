---
so: 14
ten: Thể thao năng lượng
nganh: Giày thể thao, quần áo tập, phòng gym, nước thể thao, phụ kiện chạy bộ
tu-khoa: athletic bold typography, speed energy, sportswear
---
# 14. Thể thao năng lượng

> Gợi ý định hướng, không phải khuôn. Đổi màu theo thương hiệu, pha với style khác nếu hợp sản phẩm.

## Tinh thần
Như tiếng còi xuất phát: tim đập nhanh, chữ to, hình cắt sát. Người xem thấy muốn đứng dậy và tập ngay. Hợp giày, gym, nước thể thao vì thứ bán là động lực và tốc độ.

## Gợi ý màu
| Bảng | Nền | Bề mặt | Chữ | Nhấn | Hợp khi |
|---|---|---|---|---|---|
| Đen và lime | #0A0A0A | #161616 | #FFFFFF | #C6FF00 | Giày chạy, gym, nước tăng lực |
| Trắng và đỏ cam | #F5F5F2 | #FFFFFF | #0D0D0D | #FF3B1F | Quần áo tập, giày bóng rổ |
| Xanh điện và vàng | #1230E8 | #0B20B0 | #FFFFFF | #FFE600 | Giày đa dụng, sự kiện thể thao |

Chữ trên nền từ 8:1 trở lên. Màu nhấn làm khối nền nút với chữ đen (bảng 1: 16.7:1; bảng 2: 5.5:1) hoặc chữ lớn, không dùng làm chữ nhỏ trên nền sáng.

## Gợi ý font
| Cặp | Tiêu đề | Nội dung | Ghi chú (tiếng Việt: có/không) |
|---|---|---|---|
| 1 | Anton | Archivo (400, 600) | Anton có tiếng Việt (kiểm bằng Google Fonts, kết quả 1), cần thử dấu xếp chồng trước khi chốt |
| 2 | Big Shoulders Display (800, 900) | Kanit (400) | Có tiếng Việt cả hai |
| 3 | Oswald (600, 700) | Public Sans (400, 600) | Có tiếng Việt cả hai |

Không dùng Bebas Neue cho tiếng Việt (không có glyph tiếng Việt, chỉ dùng cho chữ Latin không dấu).

## Bố cục
- Tiêu đề khổng lồ `clamp(3.5rem, 12vw, 11rem)`, viết hoa, dòng cách sát (line-height 0.9 (chỉ khi tiêu đề tiếng Anh không dấu; tiêu đề tiếng Việt dùng `line-height` >= 1.1 để không cắt dấu)), có chữ cắt qua sản phẩm hoặc người.
- Ảnh cắt sát, nghiêng 5 tới 10 độ, cạnh vát chéo (clip-path) thay vì hình chữ nhật.
- Thanh chạy chữ ngang (marquee) lặp khẩu hiệu ngắn giữa các section.
- Số liệu hiệu năng (trọng lượng, độ đệm, giờ tập) đặt thành chữ số lớn, đơn vị nhỏ.
- Lưới đậm khối: thẻ sản phẩm vuông, bảng chọn màu và cỡ nằm ngay trên ảnh.

## Chuyển động
- Nhịp nhanh, dứt khoát: ease `power4.out` hoặc `expo.out`, 0.4 tới 0.7s, vào từ cạnh khung.
- Tiêu đề tách từng chữ, trượt lên bằng mặt nạ, `stagger: 0.03`.
- ScrollTrigger `scrub: 0.6`: marquee chạy nhanh theo tốc độ cuộn, sản phẩm lướt chéo qua màn hình với `xPercent`.
- Pin một section "hiệu năng": cuộn để 3 tính năng hiện lần lượt, sản phẩm xoay đổi góc.
- Hover nút: nền đảo màu nhanh (0.2s), mũi tên bắn sang phải.

## Đưa 3D vào
- Sản phẩm (giày, bình, găng) xoay tự do khi cuộn, nghiêng góc động như đang bay; có thể "bay" ngang màn hình giữa các section.
- Ánh sáng tương phản cao: key cứng cộng rim màu nhấn (lime hoặc đỏ cam), bóng đổ sắc; vật liệu cao su mờ, lưới dệt, nhựa bóng.
- Hậu cảnh 3D: vệt tốc độ (streaks), hạt bụi bắn, đường kẻ chạy; độ mờ chuyển động (motion blur) nhẹ khi cuộn nhanh.

## Hình minh họa
Khuôn prompt TIẾNG ANH:
- Hero: `Dynamic studio product shot of [PRODUCT] tilted in mid-air, hard directional light with strong rim light in [BRAND COLOR], deep black background, speed streaks and dust particles, 35mm wide lens low angle, high contrast, sharp detail, energetic, no text.`
- Cảnh dùng sản phẩm: `Action photograph of an athlete sprinting at dawn using [PRODUCT], motion blur in the background, sweat and dust visible, 70-200mm lens, frozen peak action, high contrast color grade with [BRAND COLOR] accent, gritty urban track.`
- Họa tiết, chất liệu nền: `Abstract background of diagonal speed lines and halftone grain in black with bold [BRAND COLOR] streaks, high contrast, rough print texture, seamless.`

## Ảnh xem trước
`Website homepage hero section screenshot, desktop 16:9. Bold athletic style for a fictional running shoe brand "Voltar Run": black background, giant condensed uppercase headline "RUN FASTER.", top menu (Shoes, Apparel, Athletes, Cart), a neon lime running shoe tilted in mid-air with speed streaks, a lime button "Shop the Drop", a marquee strip of repeating words, high contrast. No real brand logos.`

## Nên tránh
- Chữ mảnh, nhạt, khoảng trắng quá nhiều: mất năng lượng, lẫn sang style tối giản.
- Dùng cùng lúc quá nhiều màu nhấn (lime, cam, xanh, hồng): lộn xộn, rẻ tiền.
- Ảnh vận động viên ghép cắt thô, bóng đổ giả: thiếu chuyên nghiệp.
- Hiệu ứng nhanh liên tục không có chỗ nghỉ, chữ chuyển quá nhanh không đọc kịp: gây khó chịu, vi phạm giảm chuyển động.
- Hứa hiệu năng ("nhanh hơn 20%") khi không có dữ liệu: mọi con số phải có nguồn từ nhà sản xuất.

## Nguồn tham khảo (tra ngày 17/10/2026)
| Website | Link | Học được gì |
|---|---|---|
| Gymshark | https://www.gymshark.com | Tiêu đề viết hoa mạnh ("A NEW ERA OF LIFTING SETS"), thanh khuyến mãi cuộn, thẻ sản phẩm kèm huy hiệu New, giọng văn ngắn và tự tin ("We Do Gym"). Màu, font: Cần xác nhận lại |
| Nike | https://www.nike.com | Khẩu hiệu cực ngắn viết hoa ("EVERY. DAY. SPEED."), băng chuyền ngang, lối vào "Shop by Sport", banner đặt tên vận động viên |
| On | https://www.on.com | Băng chuyền sản phẩm theo model và mục đích (chạy, marathon, trail), khối "Stories that move", liên kết vận động viên. Cách chụp, màu: Cần xác nhận lại |

Ghi chú: mô tả suy ra từ nội dung văn bản trang. Chưa thấy giải thưởng thiết kế nào ghi trên trang nguồn.

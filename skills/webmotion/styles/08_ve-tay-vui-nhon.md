---
so: 08
ten: Vẽ tay vui nhộn
nganh: Đồ trẻ em, mẹ và bé, ăn vặt, đồ uống thân thiện
tu-khoa: hand-drawn illustration, playful kids brand, doodle
---
# 08. Vẽ tay vui nhộn

> Gợi ý định hướng, không phải khuôn. Đổi màu theo thương hiệu, pha với style khác nếu hợp sản phẩm.

## Tinh thần
Như mở hộp bút màu của con: nét vẽ lệch nhẹ, màu kẹo, mọi thứ hơi nghiêng và biết nhún nhảy. Người xem (bố mẹ lẫn bé) thấy an toàn và muốn chạm vào. Hợp đồ trẻ em, mẹ và bé, ăn vặt vì hình vẽ tay làm sản phẩm bớt "công nghiệp".

## Gợi ý màu
| Bảng | Nền | Bề mặt | Chữ | Nhấn | Hợp khi |
|---|---|---|---|---|---|
| Kem bơ và cam | #FFF6E5 | #FFFFFF | #2B2A33 | #FF6B35 | Ăn vặt, bánh kẹo, đồ chơi |
| Mint và hồng kẹo | #E9F7EF | #FFFFFF | #1F3A33 | #FF7FA6 | Mẹ và bé, sữa, đồ dùng em bé |
| Xanh trời và vàng | #E6F3FF | #FFFFFF | #1B2A4A | #FFC83D | Đồ học, đồ chơi sáng tạo |

Chữ trên nền đạt tối thiểu 11:1. Màu nhấn dùng làm khối nền nút, hình vẽ, ghi chữ đậm trên đó bằng màu Chữ; không dùng màu nhấn làm chữ nhỏ trên nền sáng.

## Gợi ý font
| Cặp | Tiêu đề | Nội dung | Ghi chú (tiếng Việt: có/không) |
|---|---|---|---|
| 1 | Baloo 2 (700, 800) | Nunito (400, 600) | Cả hai có tiếng Việt, tròn trịa, dễ đọc |
| 2 | Mali (600, 700) | Quicksand (500) | Cả hai có tiếng Việt, Mali giống chữ viết tay bé tập viết |
| 3 | Pangolin | Nunito | Có tiếng Việt, nét tay mềm; dùng Pangolin cho vài từ nhấn thôi |

## Bố cục
- Khối bo tròn lớn (radius 24 tới 40px), viền dày 3px màu Chữ, đổ bóng cứng lệch (4px 4px 0) cho cảm giác sticker.
- Tiêu đề `clamp(2.4rem, 7vw, 6rem)`, xoay nhẹ -2 tới 2 độ từng dòng; cho phép chữ chạm hình vẽ.
- Phần cắt giữa các section dùng đường lượn sóng hoặc răng cưa vẽ tay thay vì đường thẳng.
- Sản phẩm đặt trong "bong bóng" hoặc trên đám mây, xung quanh rải sticker (sao, ngôi nhà, mặt cười) lệch nhau.
- Khoảng trắng rộng nhưng không trống: luôn có 2 tới 3 hình trang trí nhỏ trong mỗi màn hình.

## Chuyển động
- Nhịp nhanh nảy: ease `back.out(1.7)` hoặc `elastic.out(1, 0.5)`, thời lượng 0.5 tới 0.8s.
- Sticker và hình vẽ vào bằng `stagger: 0.08`, từ scale 0 và rotate -20 độ.
- ScrollTrigger `scrub: 0.6` cho các đám mây và ngôi sao trôi ngang với tốc độ khác nhau (parallax nhẹ).
- Hover nút: lún xuống (translate 4px, mất bóng) rồi bật lại, kèm nghiêng 2 độ.
- Tiêu đề tách từng chữ, chữ nhảy lên lần lượt khi vào khung nhìn.

## Đưa 3D vào
- Dùng vật liệu nhựa mờ dày, màu bão hòa, bevel to (giống đồ chơi nhựa); ánh sáng mềm, ít bóng gắt.
- Sản phẩm lắc nhẹ như bập bênh (rotation sin +-8 độ) thay vì xoay đều; nảy khi click.
- Hậu cảnh 3D: bong bóng, ngôi sao, khối tròn pastel trôi chậm, dùng shader toon hoặc outline đen để khớp nét vẽ tay.

## Hình minh họa
Khuôn prompt TIẾNG ANH, giữ nguyên phần phong cách ở mọi ảnh:
- Hero: `Hand-drawn children's book style illustration of [PRODUCT] centered, thick uneven black marker outlines, flat gouache colors, [BRAND COLOR] as main accent, soft paper grain texture, cream background, a few doodle stars and clouds around, front view, no photo realism, no text.`
- Cảnh dùng sản phẩm: `Hand-drawn storybook scene of a happy child using [PRODUCT] in a cozy room, wobbly crayon outlines, flat pastel colors with [BRAND COLOR] highlights, paper texture, slightly tilted composition, warm friendly mood, same illustration style as hero.`
- Họa tiết, chất liệu nền: `Seamless pattern of hand-drawn doodles (stars, hearts, little clouds, squiggles) in [BRAND COLOR] and cream, crayon and marker texture, uneven lines, flat colors, paper grain, top-down flat lay.`

## Ảnh xem trước
`Website homepage hero section screenshot, desktop 16:9. Hand-drawn playful style for a fictional kids snack brand "Bobo Bites": cream background, thick black wobbly outlines, big rounded headline "Snack Time Is Play Time!", top menu (Shop, Flavors, For Parents, Cart), a cheerful 3D-looking orange snack box with a smiling face floating among doodle stars and clouds, a chunky rounded orange button "Shop Now", sticker-style badges, marker and paper texture. No real brand logos.`

## Nên tránh
- Dùng đúng một bộ clipart vector bóng bẩy: mất hẳn cảm giác vẽ tay, trông như template.
- Viền mảnh, góc vuông, bóng đổ mờ: lẫn sang style công nghệ hoặc tối giản.
- Quá nhiều màu chói cùng lúc không có nền kem để "thở": rối và mệt mắt.
- Font tay vẽ cho cả đoạn dài: khó đọc, nhất là chữ có dấu tiếng Việt.
- Hoạt ảnh lặp liên tục khắp trang: bố mẹ khó tập trung đọc thông tin an toàn sản phẩm.

## Nguồn tham khảo (tra ngày 17/10/2026)
| Website | Link | Học được gì |
|---|---|---|
| Sago Mini | https://sagomini.com | Bố cục khối ảnh xen chữ cho từng sản phẩm, tiêu đề ngắn dạng khẩu hiệu ("It all starts with play."), lời chứng thực của phụ huynh. Màu, font: Cần xác nhận lại |
| Tonies | https://www.tonies.com | Thẻ sản phẩm có nhiều phiên bản màu, chia theo độ tuổi, tiêu đề lớn có emoji. Phong cách chủ yếu ảnh thật, dùng để học cách bán đồ trẻ em |
| Innocent Drinks | https://www.innocentdrinks.co.uk | Giọng văn tự giễu, tiêu đề viết thường, các ô hình xếp dọc. Nét vẽ tay cụ thể: Cần xác nhận lại |

Ghi chú: các mô tả trên suy ra từ nội dung văn bản trang, chưa xác minh được màu và font thực tế. Chưa thấy giải thưởng thiết kế nào ghi trên trang nguồn.

---
so: 20
ten: Học tập thân thiện
nganh: khóa học, đào tạo, edtech, trung tâm ngoại ngữ, sách và dụng cụ học tập, ứng dụng học
tu-khoa: friendly edtech landing page, playful learning illustration, gamified course website
---
# 20. Học tập thân thiện

> Gợi ý định hướng, không phải khuôn. Đổi màu theo thương hiệu, pha với style khác nếu hợp sản phẩm.

## Tinh thần
Người xem thấy được chào đón, không bị phán xét, và tin là mình học được. Hợp khóa học và edtech vì phụ huynh, người đi làm cần cảm giác an toàn, dễ bắt đầu; lộ trình, tiến độ, người thật cần hiện ra rõ.

## Gợi ý màu
| Bảng | Nền | Bề mặt | Chữ | Nhấn | Hợp khi |
|---|---|---|---|---|---|
| Lớp học nắng | #FFF8E7 | #FFFFFF | #1F2340 (14.4:1) | #4F46E5 (5.9:1 trên nền, chữ trắng trên nút 6.3:1) | Khóa học tổng quát, ngoại ngữ, kỹ năng |
| Bảng xanh | #12403C | #1B524D | #F7F4E9 (10.5:1 trên nền, 8.1:1 trên bề mặt) | #FFD166 (8.0:1, chữ tối trên nút 8.0:1) | Khóa học chuyên môn, đào tạo doanh nghiệp |
| Kẹo mềm | #F2F6FF | #FFFFFF | #1B2559 (13.3:1) | #CC2B42 (4.9:1, chữ trắng trên nút 5.3:1) | Học sinh, ứng dụng học, sách thiếu nhi lớn |

## Gợi ý font
| Cặp | Tiêu đề | Nội dung | Ghi chú (tiếng Việt: có/không) |
|---|---|---|---|
| A | Paytone One (đậm, tròn, vững) | Nunito Sans | Có tiếng Việt, đã kiểm cả hai. Ấm, dễ gần mà vẫn gọn; khác cặp Baloo 2 + Nunito của thẻ 08 |
| B | Lexend (thiết kế để dễ đọc) | Be Vietnam Pro | Có tiếng Việt, đã kiểm cả hai. Hợp người lớn, đào tạo doanh nghiệp |
| C | Grandstander (vui, hơi nghiêng) | Lexend | Có tiếng Việt, đã kiểm cả hai. Hợp trẻ em và ứng dụng vui |

## Bố cục
- Chia khối rõ ràng theo hành trình: Bạn là ai, bạn sẽ học gì, học thế nào, ai dạy, kết quả; mỗi khối một thông điệp.
- Tiêu đề `clamp(2.25rem, 5.5vw, 5rem)`, câu hỏi hoặc lời hứa nhỏ ("Bắt đầu từ bài đầu tiên, chỉ 10 phút").
- Hai lối vào ngay đầu trang cho hai đối tượng (người học, phụ huynh hoặc đơn vị mua); mô hình này có trên Brilliant.
- Thẻ lộ trình dạng "chặng": nhãn loại (khóa, lộ trình, chứng chỉ), tiêu đề, độ khó, số giờ; tương tự thẻ khóa của Codecademy.
- Thẻ bo tròn 20 tới 28px, nút lớn dễ bấm; minh họa nhân vật hoặc linh vật hướng dẫn xuất hiện nhất quán.

## Chuyển động
- Nhịp nảy, vui nhưng có chừng mực. `ease: "back.out(1.4)"`, `stagger: 0.06`.
- Thẻ lộ trình bật lên lần lượt khi cuộn tới (`from` `y: 40`, `scale: 0.95`), `once: true`.
- Thanh tiến độ và con số "đã học" tăng dần bằng `scrub: 0.6` khi người xem cuộn qua các chặng.
- Linh vật hoặc biểu tượng đổi biểu cảm theo từng chặng, hoặc nhún nhẹ khi rê chuột vào nút.
- Nhận xét học viên chạy ngang chậm hoặc băng chuyền; luôn có nút tạm dừng.

## Đưa 3D vào
- Sản phẩm là sách, bộ dụng cụ, thiết bị học hoặc màn hình ứng dụng: xoay nhẹ, bo tròn, chất liệu nhựa mờ và giấy; ánh sáng sáng, bóng mềm, màu bão hòa vừa.
- Có thể làm "bàn học 3D": sách, bút, cốc, laptop lơ lửng xếp thành một cảnh nhỏ, người xem rê chuột để nghiêng góc nhìn.
- Hậu cảnh: các khối hình tròn, ngôi sao, dấu tích bay chậm; giữ số lượng ít và màu pastel để không gây rối mắt.

## Hình minh họa
Khuôn prompt TIẾNG ANH, dán chung cho mọi ảnh: "friendly flat-3D illustration, soft rounded shapes, clean studio light, gentle shadows, bright warm palette with [BRAND COLOR], diverse cheerful characters with simple faces, consistent style, uncluttered background".
- Hero: "[PRODUCT] on a cozy desk with a notebook, pencil cup and a small plant, friendly rounded 3D style, soft light from the side, pastel backdrop in [BRAND COLOR], space on the left for headline, no text".
- Cảnh dùng sản phẩm: "A smiling learner of any age using [PRODUCT] at home, natural window light, 35mm, real candid feeling, warm colors, [BRAND COLOR] accent in clothing or objects".
- Họa tiết, chất liệu nền: "Seamless pattern of simple doodles: stars, pencils, books, lightbulbs and speech bubbles, soft pastel on cream, flat, evenly spaced, top-down".

## Ảnh xem trước
"Website hero section screenshot, desktop 16:9, friendly online learning brand 'BRIGHTPATH', warm cream background with indigo text, large rounded headline 'Start small. Learn big.', a smiling round mascot beside a floating 3D stack of colorful books and a progress card, two buttons 'Start free' and 'For teams', learning-path cards below with duration tags, soft pastel shapes, top menu (Courses, Paths, Teachers, Pricing), no real brand logos."

## Nên tránh
- Quá trẻ con khi đối tượng là người đi làm; chọn cặp font B và nhấn tiết chế.
- Hứa hẹn kết quả ("giỏi sau 7 ngày", "việc làm đảm bảo") mà không có nguồn; chỉ nêu số khách cung cấp.
- Màu pastel nhạt làm chữ tụt dưới tương phản 4.5:1; kiểm cả chữ trên nút.
- Lẫn sang Vẽ tay vui nhộn (08) khi đặt nét vẽ tay, bìa sổ, nét nguệch ngoạc ở mọi chỗ; style này sạch và có cấu trúc lộ trình hơn.
- Quá nhiều linh vật, bong bóng, hiệu ứng cùng lúc làm người học mất tập trung.

## Nguồn tham khảo (tra 17/10/2026)
| Website | Link | Học được gì |
|---|---|---|
| Brilliant | https://www.brilliant.org | Hero có hai nút theo đối tượng ("I'm a learner", "I'm a parent or teacher"); gia sư nhân vật Koji gợi ý và vẽ phác trong bài; giọng ấm, trấn an; ảnh người thật trong nhà và lớp học. Màu và nét vẽ thật Cần xác nhận lại |
| Codecademy | https://www.codecademy.com | Thứ tự khối: đăng ký, bằng chứng xã hội, khóa nổi bật, khối "Designed for progress", "Learn by doing", câu chuyện học viên; thẻ khóa có loại, độ khó, số giờ. Học: cấu trúc trang bán khóa. Hình thức Cần xác nhận lại |
| Khan Academy | https://www.khanacademy.org | Trang truy cập được, CSS khai báo font Inter. Chưa đọc được nội dung và bố cục: Cần xác nhận lại |

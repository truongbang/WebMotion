---
so: 09
ten: Y tế sạch, đáng tin
nganh: Phòng khám, dược, bảo hiểm sức khỏe, thiết bị y tế gia đình
tu-khoa: clean healthcare, trust, calm medical ui
---
# 09. Y tế sạch, đáng tin

> Gợi ý định hướng, không phải khuôn. Đổi màu theo thương hiệu, pha với style khác nếu hợp sản phẩm.

## Tinh thần
Như bước vào phòng khám sạch, sáng, nhân viên nói chậm và rõ. Người xem thấy yên tâm, không bị ép mua. Hợp ngành y tế, dược, bảo hiểm vì tin cậy quan trọng hơn gây choáng.

## Gợi ý màu
| Bảng | Nền | Bề mặt | Chữ | Nhấn | Hợp khi |
|---|---|---|---|---|---|
| Trắng và xanh ngọc | #F7FAFC | #FFFFFF | #12263A | #0E7C86 | Phòng khám, thiết bị y tế |
| Xanh lá dịu | #F3F8F4 | #FFFFFF | #1B3326 | #1F7A4D | Dược, thực phẩm chức năng |
| Xanh dương tin cậy | #EEF4FF | #FFFFFF | #0F2342 | #2457D6 | Bảo hiểm, bệnh viện, telehealth |

Chữ trên nền từ 12:1 trở lên; chữ trắng trên nút nhấn đạt từ 4.7:1. Dành đỏ cho cảnh báo thật sự, không dùng làm màu trang trí.

## Gợi ý font
| Cặp | Tiêu đề | Nội dung | Ghi chú (tiếng Việt: có/không) |
|---|---|---|---|
| 1 | Lexend (500, 600) | Public Sans (400, 600) | Cả hai có tiếng Việt; Lexend thiết kế cho dễ đọc |
| 2 | Manrope (600, 700) | Source Serif 4 (400) cho trích dẫn bác sĩ | Có tiếng Việt cả hai |
| 3 | Be Vietnam Pro (600) | Be Vietnam Pro (400) | Có tiếng Việt, một họ font cho gọn |

## Bố cục
- Lưới 12 cột, khoảng trắng rộng (section padding `clamp(4rem, 9vw, 8rem)`), thẻ bo góc 16px, viền 1px xám nhạt, bóng rất mềm.
- Tiêu đề `clamp(2rem, 4.5vw, 3.75rem)`, câu trọn ý bằng ngôn ngữ đời thường, không thuật ngữ trừ khi cần.
- Số liệu tin cậy (số bệnh nhân, đánh giá sao, năm hoạt động) đặt thành hàng ngay dưới hero, kèm nguồn nhỏ.
- Nút hành động chính cố định rõ (Đặt lịch, Tư vấn), số điện thoại và giờ làm việc hiển thị sớm.
- Ảnh người thật, ánh sáng tự nhiên; sản phẩm đặt trên nền sáng, nhiều khoảng thở quanh.

## Chuyển động
- Nhịp chậm và êm: ease `power2.out`, 0.7 tới 1s, không nảy, không xoay gắt.
- Phần tử hiện dần từ dưới 24px lên, `stagger: 0.1`, kích hoạt ở `start: "top 85%"`.
- Số liệu đếm từ 0 lên khi vào khung (`gsap.to` đối tượng, `snap`), chỉ chạy một lần.
- ScrollTrigger `scrub: 0.6` chỉ dùng cho một cảnh minh họa chính (ví dụ sản phẩm tách lớp), phần còn lại giữ tĩnh.
- Tôn trọng `prefers-reduced-motion`: tắt hết hiệu ứng trượt, chỉ giữ fade.

## Đưa 3D vào
- Sản phẩm (hộp thuốc, máy đo, thiết bị) dưới ánh sáng studio mềm: một đèn key lớn, đèn fill yếu, hắt môi trường trắng.
- Vật liệu sứ trắng, nhựa mờ, kim loại chải; xoay chậm theo cuộn, dừng ở các góc nhìn có chú thích.
- Hậu cảnh 3D tiết chế: vài hạt hoặc vòng tròn mờ xanh nhạt trôi rất chậm, độ trong suốt thấp; không dùng hiệu ứng "khoa học viễn tưởng".

## Hình minh họa
Khuôn prompt TIẾNG ANH:
- Hero: `Clean studio product photograph of [PRODUCT] on a soft white-to-pale-blue seamless background, soft diffused daylight from the left, 85mm lens, shallow depth of field, subtle floor reflection, [BRAND COLOR] used only as a small accent, calm clinical mood, lots of negative space.`
- Cảnh dùng sản phẩm: `Natural light lifestyle photo of a friendly adult using [PRODUCT] at home near a bright window, 50mm lens, soft focus background, white and pale teal palette with [BRAND COLOR] accent, candid and reassuring, uncluttered composition.`
- Họa tiết, chất liệu nền: `Subtle abstract background of soft overlapping circles and gentle gradients in pale blue and white with a hint of [BRAND COLOR], matte paper feel, very low contrast, generous empty space, no medical symbols.`

## Ảnh xem trước
`Website homepage hero section screenshot, desktop 16:9. Clean medical style for a fictional clinic brand "Calmora Health": white and soft teal palette, top menu (Services, Doctors, Insurance, Contact), large friendly headline "Care that listens.", a row of trust stats (4.9 rating, 20,000 patients), a rounded teal button "Book a visit", a calm studio render of a digital thermometer on a white background with soft shadow, rounded cards. No real brand logos.`

## Nên tránh
- Chữ thập đỏ, ống nghe, ảnh stock bác sĩ cười gượng: sáo rỗng, giảm tin cậy.
- Tông xanh neon hoặc gradient rực rỡ: lẫn sang style công nghệ.
- Hứa hẹn tuyệt đối ("khỏi 100%") hoặc số liệu không nguồn: vừa mất tin, vừa có rủi ro pháp lý.
- Chữ nhỏ xám nhạt trên nền trắng: người lớn tuổi khó đọc, vi phạm tương phản.
- Hiệu ứng cuộn dày đặc làm người đang lo lắng thấy chóng mặt.

## Nguồn tham khảo (tra ngày 17/10/2026)
| Website | Link | Học được gì |
|---|---|---|
| Alan | https://alan.com | Số liệu tin cậy (thành viên, đánh giá sao, tỷ lệ xử lý) đặt nổi bật, minh họa và ảnh chụp app xen kẽ, nhấn mạnh có bác sĩ giám sát. Màu, font: Cần xác nhận lại |
| Oscar Health | https://www.hioscar.com | Thanh điều hướng theo đối tượng (Mua gói, Thành viên, Nhà tuyển dụng), hai nút rõ ("Shop plans", "Find care"), chú thích nguồn số liệu ngay cạnh khẳng định, hiện số điện thoại và giờ hỗ trợ |
| One Medical | https://www.onemedical.com | Mở được bằng curl (200), nhưng WebFetch bị chặn 403 nên chưa đọc được nội dung; chỉ nên mở xem trực tiếp. Cần xác nhận lại các chi tiết thiết kế |

Ghi chú: chưa thấy giải thưởng thiết kế nào ghi trên trang nguồn.

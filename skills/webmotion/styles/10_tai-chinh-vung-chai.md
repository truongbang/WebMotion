---
so: 10
ten: Tài chính vững chãi
nganh: Ngân hàng, đầu tư, quản lý tài sản, fintech, bảo hiểm nhân thọ
tu-khoa: fintech trust, navy and gold, editorial serif
---
# 10. Tài chính vững chãi

> Gợi ý định hướng, không phải khuôn. Đổi màu theo thương hiệu, pha với style khác nếu hợp sản phẩm.

## Tinh thần
Như bước vào sảnh ngân hàng lâu đời: tường đá, ánh đèn ấm, giọng nói điềm đạm. Người xem thấy tiền của mình an toàn và người phía sau biết mình đang làm gì. Hợp ngân hàng, đầu tư vì cảm giác kiểm soát và thận trọng là thứ họ mua.

## Gợi ý màu
| Bảng | Nền | Bề mặt | Chữ | Nhấn | Hợp khi |
|---|---|---|---|---|---|
| Navy và vàng đồng | #0B1F3A | #12305A | #F3F5F8 | #C9A24B | Đầu tư, quản lý tài sản cao cấp |
| Giấy trắng và xanh rừng | #FAF8F3 | #FFFFFF | #14202B | #0F5C4D | Ngân hàng, tiết kiệm, bảo hiểm |
| Than chì và xanh lam | #F2F4F7 | #FFFFFF | #101828 | #1D4ED8 | Fintech B2C, ví, thanh toán |

Chữ trên nền từ 15:1 trở lên; chữ trắng trên nút nhấn đạt từ 6.7:1 (bảng 2, 3). Với vàng đồng, dùng làm đường kẻ và số nhấn trên nền navy (đạt 6.9:1).

## Gợi ý font
| Cặp | Tiêu đề | Nội dung | Ghi chú (tiếng Việt: có/không) |
|---|---|---|---|
| 1 | Newsreader (500, 600) | IBM Plex Sans (400, 500) | Cả hai có tiếng Việt, serif biên tập cho cảm giác uy tín |
| 2 | Source Serif 4 (600) | Manrope (400, 600) | Có tiếng Việt cả hai |
| 3 | Roboto Serif (500) | Archivo (400, 500) | Có tiếng Việt cả hai, hợp bảng số liệu |

Số liệu dùng `font-variant-numeric: tabular-nums` để cột thẳng hàng.

## Bố cục
- Lưới chặt 12 cột, đường kẻ mảnh 1px chia section như báo cáo thường niên; bo góc nhỏ (4 tới 8px) hoặc không bo.
- Tiêu đề `clamp(2.25rem, 5vw, 4.5rem)`, serif, tối đa 2 dòng, giọng khẳng định ngắn.
- Con số lớn (lãi suất, tài sản quản lý, số khách) đặt thành hàng, có ghi chú nhỏ và điều kiện áp dụng ngay bên dưới.
- Sản phẩm (thẻ, app) đặt lệch phải, nghiêng nhẹ, bên trái là thông điệp và một CTA duy nhất.
- Có khu vực "Bảo mật và tuân thủ" riêng: chứng nhận, bảo hiểm tiền gửi, cảnh báo rủi ro; để chữ đủ lớn, không giấu.

## Chuyển động
- Nhịp chậm và chắc: ease `power3.out` hoặc `expo.out`, 0.9 tới 1.2s, không nảy.
- Số đếm lên bằng `gsap.to` với `snap`, kích hoạt một lần ở `top 80%`.
- Đường kẻ vẽ dần từ trái sang phải (scaleX 0 tới 1, `transformOrigin: left`) khi vào khung.
- ScrollTrigger pin một biểu đồ đường, `scrub: 0.6` vẽ đường (strokeDashoffset) theo cuộn.
- Tránh stagger ồn ào; thẻ hiện lần lượt cách nhau 0.12s là đủ.

## Đưa 3D vào
- Thẻ thanh toán 3D vật liệu kim loại chải hoặc nhựa mờ, ánh sáng key lạnh cộng rim vàng; xoay chậm theo cuộn.
- Hoặc khối hình học đơn giản (hình trụ xếp tầng như cột đồng xu) dùng làm biểu đồ 3D mờ phía sau.
- Hậu cảnh: lưới điểm mờ, hạt rất ít, sương navy; tuyệt đối không tiền bay hay tia sáng chói.

## Hình minh họa
Khuôn prompt TIẾNG ANH:
- Hero: `Premium product photograph of [PRODUCT] (a metal payment card) on dark navy stone surface, key light from upper left, thin warm gold rim light, 100mm macro lens, shallow depth of field, matte brushed texture, [BRAND COLOR] as subtle accent, refined and calm, generous negative space.`
- Cảnh dùng sản phẩm: `Editorial photo of a confident professional reviewing finances on a tablet in a quiet modern office, window light, 50mm lens, muted navy and warm neutral tones, [BRAND COLOR] accent in one object, shallow depth of field, serious and reassuring, no stock-photo smiles.`
- Họa tiết, chất liệu nền: `Subtle engraved banknote-style guilloche line pattern in dark navy with faint gold lines and a hint of [BRAND COLOR], fine linework, matte paper feel, low contrast, seamless.`

## Ảnh xem trước
`Website homepage hero section screenshot, desktop 16:9. Serious finance style for a fictional private banking brand "Harbor and Vale": deep navy background, elegant serif headline "Wealth, held with care.", thin gold divider lines, top menu (Banking, Invest, Insights, Security), a row of three stats (14 years, 1.2M clients, 4.9 rating), a brushed metal credit card rendered in 3D at an angle on the right, a restrained gold-outlined button "Open an account". No real brand logos.`

## Nên tránh
- Biểu đồ nến xanh đỏ lấp lánh, tiền bay, mũi tên đi lên: trông như sàn cá cược.
- Hứa lãi suất hoặc lợi nhuận tuyệt đối không kèm điều kiện: mất tin và có rủi ro pháp lý.
- Quá nhiều màu nhấn: chỉ một màu nhấn, còn lại là trung tính.
- Hiệu ứng nảy, xoay nhanh: đi ngược cảm giác vững chãi.
- Ảnh stock người bắt tay, tòa nhà kính: sáo rỗng.

## Nguồn tham khảo (tra ngày 17/10/2026)
| Website | Link | Học được gì |
|---|---|---|
| Mercury | https://mercury.com | Hero ngắn kèm một ô nhập email, số liệu xã hội (khách hàng, đánh giá app, khối lượng giao dịch), mục bảo mật riêng, ghi rõ tuyên bố pháp lý về ngân hàng đối tác |
| Stripe | https://stripe.com | Số lớn nổi bật ("$1.9T", "99.999%"), dải logo khách hàng, lưới ô kiểu bento, liên kết trang trạng thái hệ thống; chi tiết màu, font: Cần xác nhận lại |
| Wealthfront | https://www.wealthfront.com | Chỉ số lớn (số khách, tài sản quản lý, số năm), logo báo chí và giải thưởng bên thứ ba, lời chứng thực ghi rõ ngày làm khách, chú thích điều khoản ngay sát khẳng định |

Ghi chú: các mô tả suy ra từ nội dung văn bản trang, chưa xác minh được màu và font thực tế. Không xác nhận được giải thưởng thiết kế nào của ba site này.

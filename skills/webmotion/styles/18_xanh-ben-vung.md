---
so: 18
ten: Xanh bền vững
nganh: năng lượng sạch, xe điện, pin, điện mặt trời, thiết bị tiết kiệm điện, sản phẩm thân thiện môi trường
tu-khoa: sustainable tech, clean energy website, electric vehicle landing
---
# 18. Xanh bền vững

> Gợi ý định hướng, không phải khuôn. Đổi màu theo thương hiệu, pha với style khác nếu hợp sản phẩm.

## Tinh thần
Người xem thấy sạch, nhẹ, có hy vọng và đáng tin: công nghệ đứng cạnh thiên nhiên chứ không đè lên nó. Hợp xe điện và năng lượng sạch vì cần vừa hiện đại vừa chứng minh được con số, không chỉ nói đẹp.

## Gợi ý màu
| Bảng | Nền | Bề mặt | Chữ | Nhấn | Hợp khi |
|---|---|---|---|---|---|
| Lá và trời | #F3F8F1 | #FFFFFF | #0F2A1D (14.2:1) | #0E7A43 (5.0:1 trên nền, chữ trắng trên nút 5.4:1) | Xe điện, thiết bị gia đình, điện mặt trời |
| Đêm điện | #07130E | #0F2218 | #E8F5EC (16.9:1) | #5CF2A0 (13.2:1, chữ tối trên nút 13.2:1) | Pin, trạm sạc, công nghệ cao cấp |
| Bình minh gió | #EAF4FA | #FFFFFF | #0B2536 (14.1:1) | #086A8C (5.5:1, chữ trắng trên nút 6.1:1) | Điện gió, nước sạch, thiết bị tiết kiệm năng lượng |

## Gợi ý font
| Cặp | Tiêu đề | Nội dung | Ghi chú (tiếng Việt: có/không) |
|---|---|---|---|
| A | Plus Jakarta Sans (đậm 700 tới 800) | Hanken Grotesk | Có tiếng Việt, đã kiểm cả hai. Sạch, hiện đại |
| B | Fraunces (nhẹ, ấm, có chân mềm) | Manrope | Có tiếng Việt, đã kiểm cả hai. Pha chút hữu cơ cho thương hiệu thân thiện |
| C | Epilogue | IBM Plex Mono | Có tiếng Việt, đã kiểm cả hai. Mono dùng cho số liệu như kWh, km, % |

## Bố cục
- Nhiều khoảng trắng, chia khối rõ ràng; một cột chữ hẹp đi cùng ảnh hoặc cảnh 3D lớn.
- Tiêu đề `clamp(2.5rem, 6.5vw, 6rem)`, ngắn và khẳng định ("Đi xa hơn, nhẹ hơn").
- Dải số liệu lớn (tầm hoạt động, hiệu suất, lượng CO2 tránh được) với số cỡ `clamp(3rem, 8vw, 7rem)`; mỗi số có nguồn và ghi chú đơn vị nhỏ phía dưới. Chỉ dùng số khách hàng cung cấp.
- Thẻ bo góc vừa (16 tới 24px), bóng rất nhẹ, không viền dày.
- Biểu đồ đơn giản (đường, cột) một màu nhấn xanh; không dùng ba màu trở lên trong một biểu đồ.

## Chuyển động
- Nhịp chậm vừa, thở nhẹ. `ease: "power3.out"`, 1 tới 1.4 giây.
- Số liệu đếm lên khi vào khung nhìn (`gsap.to` một đối tượng `{val}` với `snap`), `once: true`.
- `ScrollTrigger` pin sản phẩm, `scrub: 0.6` chuyển qua 3 cảnh: ngoại thất, bên trong, sạc hoặc vận hành.
- Đường mảnh vẽ dần (`strokeDashoffset`) mô tả dòng năng lượng đi từ nguồn tới sản phẩm.
- Nền chuyển màu rất chậm theo cuộn (sáng sang xanh lá nhạt) bằng `scrub: 1`.

## Đưa 3D vào
- Sản phẩm xoay chậm trên mặt nền sáng; ánh sáng ban ngày dịu (HDRI trời trong, một đèn mặt trời chếch), bóng mềm. Vật liệu sơn bóng vừa (`clearcoat`), nhựa tái chế mờ, kim loại chải.
- Cho phép tách lớp sản phẩm (exploded view) khi cuộn để chỉ pin, mô tơ, tấm pin: học được cách giải thích bằng 3D.
- Hậu cảnh: lá hoặc hạt phấn trôi rất nhẹ, một tia sáng chạy dọc dây dẫn; tránh sương dày và hạt neon vì lẫn sang style công nghệ tối.

## Hình minh họa
Khuôn prompt TIẾNG ANH, dán chung cho mọi ảnh: "natural daylight photography, clean airy composition, 35mm lens, soft shadows, fresh greens and clear sky, matte materials, optimistic documentary feel, palette [BRAND COLOR] with white and soft green, subtle film grain, no heavy filters".
- Hero: "[PRODUCT] on an empty scenic road or rooftop at golden morning light, dew on grass, wide composition with generous sky, clean modern product design, 35mm, no text".
- Cảnh dùng sản phẩm: "A family or a technician using [PRODUCT] at home in a sunny Vietnamese neighborhood, natural light, real people, plants in the foreground, calm cheerful mood, [BRAND COLOR] accents".
- Họa tiết, chất liệu nền: "Seamless texture of soft recycled paper with faint leaf veins and thin line-art of wind and sun, pale green and off-white, flat even lighting, top-down".

## Ảnh xem trước
"Website hero section screenshot, desktop 16:9, sustainable electric scooter brand 'VERDA MOTION', soft off-white and pale green background, large clean sans headline 'Go far. Leave light.', a matte forest-green electric scooter in a sunlit 3D scene with soft shadows, three small stat tiles (range, charge time, recycled materials), minimal menu (Models, Technology, Impact, Reserve), one green pill button, airy and optimistic, no real brand logos."

## Nên tránh
- Tô xanh lá nhạt kèm biểu tượng cây, giọt nước, quả địa cầu cho đủ "xanh": nhìn như quảng cáo chung chung.
- Tuyên bố môi trường mơ hồ ("100% thân thiện", "không phát thải") không kèm nguồn; chỉ nêu số khách đưa và ghi cách tính.
- Nền đen và neon xanh quá nhiều làm lẫn sang Điện ảnh tối (01) hoặc Bento công nghệ (07).
- Ảnh stock cánh đồng, tuabin giống mọi trang; thay bằng ảnh sản phẩm trong bối cảnh Việt Nam.
- Chữ xanh nhạt trên nền trắng tụt tương phản dưới 4.5:1.

## Nguồn tham khảo (tra 17/10/2026)
| Website | Link | Học được gì |
|---|---|---|
| Rivian | https://www.rivian.com | Tiêu đề trang "Electric Vehicles Designed For Adventure"; CSS dùng font riêng Adventure và Canela. Học: ghép chữ không chân riêng với chữ có chân cho xe điện thân thiện thiên nhiên. Chưa xem được ảnh thật: màu và bố cục Cần xác nhận lại |
| Polestar | https://www.polestar.com | Dùng font riêng Polestar Unica trong CSS; trang rất nhẹ (khoảng 62 KB HTML). Học: tiết chế, ít chữ. Phần hình ảnh Cần xác nhận lại |
| Orsted | https://orsted.com | Hero là một câu khẳng định lớn, dưới là băng chuyền thẻ ảnh kèm tiêu đề ngắn, số liệu công suất đặt trong phần giới thiệu; giọng nói thừa nhận cả mặt trái. Học: số liệu cụ thể và thái độ trung thực |

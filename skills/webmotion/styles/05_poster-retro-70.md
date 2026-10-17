---
so: 05
ten: Poster retro thập niên 70
nganh: bia thủ công, cà phê, nước giải khát, thời trang đường phố, quán nhậu, đĩa nhạc
tu-khoa: 70s retro poster, warm earth tones, groovy serif
---
# 05. Poster retro thập niên 70

> Gợi ý định hướng, không phải khuôn. Đổi màu theo thương hiệu, pha với style khác nếu hợp sản phẩm.

## Tinh thần
Như tấm poster hòa nhạc hay bao bì soda thập niên 70 vẫn còn thơm mùi giấy cũ: màu cam cháy, mù tạt, nâu đất, chữ có chân tròn mập, họa tiết sóng và vòng cung. Người xem thấy ấm, vui, hoài niệm, nên hợp bia, cà phê, thời trang đường phố nơi thương hiệu muốn có "chất riêng".

## Gợi ý màu
| Bảng | Nền | Bề mặt | Chữ | Nhấn | Hợp khi |
|---|---|---|---|---|---|
| Cam cháy, mù tạt | #F3E2C3 | #E8CFA0 | #3B2314 | #9E3D0B (cam cháy), phụ #E0A526 (mù tạt, chỉ làm khối) | Cà phê, bia, bao bì thủ công |
| Olive, nâu | #EFE3C8 | #D9C9A0 | #2B2A1A | #4F5E22 | Trà, nước ép, thời trang đất |
| Đêm 70s | #2A1810 | #3D2418 | #F6E7C8 | #F2A33A | Quầy bar, đĩa nhạc, giày sneaker |

Chữ trên nền đạt 11.4:1 tới 13.9:1; màu nhấn trên nền đạt từ 5.3:1 (chỉ đặt trên nền, không đặt trên bề mặt tối hơn). Thêm màu phụ xanh ngọc #2E7D74 hoặc đỏ gạch #B23A2B cho họa tiết, không cho chữ nhỏ.

## Gợi ý font
| Cặp | Tiêu đề | Nội dung | Ghi chú (tiếng Việt: có/không) |
|---|---|---|---|
| 1 | Fraunces (700, 900; bật trục SOFT 100 cho nét mềm kiểu Cooper) | Chivo (400) | Có tiếng Việt cả hai |
| 2 | Yeseva One (400) | Epilogue (400) | Yeseva có tiếng Việt (đã kiểm), chỉ một độ đậm; Epilogue có tiếng Việt |
| 3 | Baloo 2 (700, 800) tròn mập | Lora (400) | Có tiếng Việt cả hai |

Cú pháp tải trục SOFT của Fraunces: `https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght,SOFT@9..144,700..900,0..100&display=swap`, rồi `font-variation-settings:"SOFT" 100`.

## Bố cục
- Bố cục poster: một khối trung tâm lớn, viền khung dày, chữ xếp cong hoặc xếp bậc, nền có sóng nhiều lớp hoặc vòng cung đồng tâm (kiểu cầu vồng 70s).
- Tiêu đề `clamp(3rem, 9vw, 9rem)`, chữ có chân đậm tròn, giãn chữ hơi âm; câu ngắn có chất khẩu hiệu ("Rang chậm. Uống chậm.").
- Mỗi mục là một "tấm poster": nền màu riêng, một họa tiết lớn (mặt trời, sóng, hoa cúc) và sản phẩm đặt chồng lên.
- Nút dạng tem hoặc viên thuốc bo tròn hẳn, có viền đôi hoặc nét đứt bên trong như con dấu.
- Có lớp nhiễu hạt giấy (grain) mỏng phủ toàn trang để khỏi phẳng như số hóa.

## Chuyển động
- Nhịp vừa phải, vui, hơi lắc lư: ease `power2.out` kèm `back.out(1.4)`, 0.7 tới 1.1s.
- Vòng cung và sóng "mở ra" từ tâm: `scale` từ 0.6 lên 1 và `scrub: 0.6`; các dải sóng trượt ngược chiều nhau khi cuộn.
- Chữ tiêu đề trồi lên từng chữ, mỗi chữ lệch góc nhỏ (`rotate` ngẫu nhiên -3 tới 3), `stagger: 0.04`.
- Sản phẩm trôi lơ lửng nhẹ vô tận (`yoyo`, `repeat: -1`, `sine.inOut`), tạm dừng khi cuộn nhanh.
- Chuyển cảnh bằng "tờ poster" trượt đè từ dưới lên, mỗi tờ một màu nền.

- Mẹo đã kiểm (trang thử Camel 17/10/2026): sinh ảnh hero vòng cung đồng tâm có **tâm trống** rồi đặt sản phẩm 3D vào tâm; mỗi section là một "tờ poster" màu khác, mép trên lượn sóng (mask SVG) trượt đè tờ trước.
- CSS hạt giấy phủ toàn trang: `body::after{content:"";position:fixed;inset:0;pointer-events:none;opacity:.12;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160'%3E%3Cfilter id='n'%3E%3CfeTurbulence baseFrequency='.9' numOctaves='2'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E")}`.
- Nút kiểu tem: viền đôi bằng `border:3px solid` cộng `outline:2px solid` lệch `outline-offset:3px`, bo tròn lớn.

## Đưa 3D vào
- Sản phẩm (lon, chai, hộp) dưới ánh sáng ấm như đèn đường chiều tối, bóng mềm màu nâu; vật liệu nhám có chút xước, nhãn dán giấy cũ.
- Dùng màu phẳng và sắc độ ấm, bớt phản chiếu bóng loáng; có thể thêm lớp lọc hạt giấy lên canvas 3D (`post-processing` nhẹ).
- Hậu cảnh 3D: vòng tròn đồng tâm nhiều màu xoay chậm, bông hoa phẳng, nửa mặt trời nhô sau sản phẩm; tất cả tô màu phẳng.

## Hình minh họa
Khuôn prompt TIẾNG ANH:
- Hero: `Vintage 1970s poster style illustration of [PRODUCT] in front of concentric rainbow arcs and a half sun, warm burnt orange, mustard and brown palette with [BRAND COLOR] accent, screen-print texture with visible halftone grain, rounded chunky serif lettering feel, slightly faded paper, flat shapes, no gradients.`
- Cảnh dùng sản phẩm: `Warm 1970s film photograph of friends sharing [PRODUCT] on a vintage sofa with wood paneling and plants, Kodak Ektachrome color cast, 35mm lens, soft flash, grain, sunlit orange tones with a [BRAND COLOR] accent.`
- Họa tiết, chất liệu nền: `Seamless retro pattern of wavy stripes and groovy daisies in burnt orange, mustard, olive and cream with [BRAND COLOR], screen-printed on aged paper, subtle ink misregistration, no text.`

## Ảnh xem trước
`Website homepage hero section screenshot, desktop 16:9. Retro 1970s poster style for a fictional coffee roaster "Sunday Roast Co.": warm cream background with concentric orange and mustard arcs, top menu (Beans, Subscribe, Story, Cafes) in a rounded retro serif, huge chunky headline "Roast slow. Sip slow.", a brown coffee bag with a groovy sun label floating in front, rounded stamp-style button "Shop beans", subtle paper grain. No real brand logos.`

## Nên tránh
- Neon tím, hồng chói, hiệu ứng chrome: đó là thập niên 80 hoặc Y2K, lẫn sang style 17.
- Màu quá bão hòa hoặc sạch: retro cần màu hơi ngả bụi, có nhiễu hạt; bản số hóa phẳng sẽ mất hồn.
- Chữ hoa văn cầu kỳ khó đọc ở cỡ nhỏ: dùng chữ trang trí cho tiêu đề, nội dung phải rõ.
- Nhồi nhiều họa tiết cùng lúc (sóng, hoa, vòng cung, hình học): chọn một họa tiết chủ đạo.
- Chữ nhấn cam hoặc mù tạt đặt trên nền bề mặt tối hơn: không đủ tương phản.

## Nguồn tham khảo (tra ngày 17/10/2026)
| Website | Link | Học được gì |
|---|---|---|
| Poppi | https://www.drinkpoppi.com/ | Thanh đầu trang hồng đậm #ec008c (theo thẻ theme-color), dải chữ chạy màu vàng, ảnh lon cam rực toàn khung hình, logo chữ có chân tròn mập; màu rực kiểu pop hoài cổ (cách gọi "gợi 70s" là nhận xét của em, Cần xác nhận lại) |
| Olipop | https://drinkolipop.com/ | Trang nguồn khai báo font WindsorEF (chữ có chân kiểu thập niên 70) và Ano; màu thường dùng xanh lục đậm #034638, kem #fff6ea, vàng #fdda79. Chưa chụp được màn hình: bố cục Cần xác nhận lại |
| BrewDistrict24 | https://brewdistrict24.com/nl | Đạt Site of the Day ngày 25/11/2023 (đã đọc ở https://www.awwwards.com/sites/brewdistrict24). Nền kem #f8f7e5, logo khung đen, tiêu đề chữ khối đậm có nét cắt, nút bo tròn xanh lá và đen có viền đứt bên trong như tem |

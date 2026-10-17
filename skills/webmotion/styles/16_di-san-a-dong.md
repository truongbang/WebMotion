---
so: 16
ten: Di sản Á Đông, văn hóa Việt
nganh: trà, gốm sứ, sơn mài, quà tặng, đặc sản, du lịch văn hóa, nghề thủ công
tu-khoa: Vietnamese heritage design, lacquer ceramic craft website, oriental minimal editorial
---
# 16. Di sản Á Đông, văn hóa Việt

> Gợi ý định hướng, không phải khuôn. Đổi màu theo thương hiệu, pha với style khác nếu hợp sản phẩm.

## Tinh thần
Người xem thấy chậm lại, trang nghiêm mà ấm: như bước vào một gian trưng bày nhỏ có mùi trà và gỗ cũ. Hợp hàng thủ công và quà tặng vì kể được câu chuyện nghề, người làm, chất liệu, chứ không chỉ khoe món đồ.

## Gợi ý màu
| Bảng | Nền | Bề mặt | Chữ | Nhấn | Hợp khi |
|---|---|---|---|---|---|
| Sơn mài | #1B1410 | #2A1D16 | #F1E6D0 (14.7:1) | #D9A84A vàng đồng (8.4:1, chữ tối trên nút 8.4:1) | Sơn mài, quà tặng cao cấp, trà đặc biệt |
| Gốm men chàm | #F5EFE3 | #EADFCB | #1E2D4F (11.9:1) | #B5452E đỏ gạch (4.8:1 trên nền, chữ trắng trên nút 5.4:1) | Gốm Bát Tràng, đồ gia dụng thủ công, trà |
| Trà sen | #EEF0E3 | #DDE3CC | #26301F (11.9:1) | #8A5A2B nâu gỗ (5.1:1, chữ trắng trên nút 5.9:1) | Trà, nông sản, du lịch văn hóa nhẹ nhàng |

## Gợi ý font
| Cặp | Tiêu đề | Nội dung | Ghi chú (tiếng Việt: có/không) |
|---|---|---|---|
| A | Noto Serif Display | Be Vietnam Pro | Có tiếng Việt, đã kiểm. Dấu đẹp, hợp trang trọng |
| B | Spectral (nghiêng nhẹ cho câu thơ) | Hanken Grotesk | Có tiếng Việt, đã kiểm. Nhẹ và hiện đại hơn |
| C | Newsreader | Noto Sans | Có tiếng Việt, đã kiểm. Hợp bài kể chuyện dài |

## Bố cục
- Bố cục thưa, đối xứng tĩnh hoặc chia dọc kiểu cuộn tranh: một cột chữ hẹp bên một cột ảnh cao.
- Tiêu đề `clamp(2.5rem, 6vw, 6.5rem)`, tiết chế, nhiều khoảng thở; có thể xếp một cột chữ dọc ngắn (ví dụ tên nghề) làm điểm nhấn như tấm biển.
- Họa tiết chỉ làm viền, đường phân cách hoặc nền chìm rất mờ (độ mờ dưới 8%): hoa văn hồi văn, sóng nước, cánh sen, mây. Dùng khi hiểu nguồn gốc; không dùng biểu tượng tôn giáo, hình thờ cúng, chữ Hán hoặc chữ Nôm nếu không chắc nghĩa.
- Mỗi sản phẩm đi kèm "thẻ nghề": người làm, nơi làm, chất liệu, số công đoạn. Chỉ ghi thông tin có thật từ khách hàng.
- Con dấu đỏ vuông nhỏ làm logo phụ hoặc dấu xác nhận thủ công, đặt lệch góc.

## Chuyển động
- Nhịp chậm, đều, nhẹ. `ease: "power2.out"`, thời lượng 1.2 tới 1.6 giây, chữ hiện dần bằng `opacity` và `y: 24`, không giật.
- Ảnh hiện bằng mặt nạ `clip-path` kéo từ dưới lên như mở màn, `scrub: 0.6`.
- Phần kể quy trình làm nghề dùng `pin` một khung, mỗi bước (nhào đất, tráng men, phủ sơn) thay nhau theo tiến độ cuộn.
- Parallax rất nhẹ (chênh 8 tới 12%) giữa ảnh và khung chữ; đường kẻ mảnh vẽ dần bằng `strokeDashoffset`.
- Tránh `stagger` nhanh và hiệu ứng nảy.

## Đưa 3D vào
- Đặt sản phẩm (ấm, bình, hộp sơn mài) xoay thật chậm trên bệ đá hoặc gỗ tối, có tự dừng khi người xem rê chuột để ngắm.
- Ánh sáng mềm từ một cửa sổ lớn, bóng đổ dài; vật liệu men có phản chiếu mờ (`roughness` 0.25, `clearcoat` nhẹ), sơn mài bóng sâu, gốm mộc nhám.
- Hậu cảnh: khói trà hoặc sương mỏng bằng hạt sáng chậm; bóng lá tre đổ lên tường dưới dạng texture chuyển động nhẹ.

## Hình minh họa
Khuôn prompt TIẾNG ANH, dán chung cho mọi ảnh: "still life photography, soft window light from the left, 85mm lens, shallow depth of field, matte handmade textures, warm natural tones with deep [BRAND COLOR] accents, quiet minimalist composition with generous negative space, subtle film grain".
- Hero: "[PRODUCT] placed on a dark aged wooden table, a single soft window light, thin steam or incense-free mist, handmade imperfections visible, deep [BRAND COLOR] backdrop, 85mm, no text".
- Cảnh dùng sản phẩm: "Close-up of artisan hands using or finishing [PRODUCT] in a small Vietnamese workshop, natural daylight, shallow focus, visible texture of clay, lacquer or tea leaves, warm earthy palette with [BRAND COLOR]".
- Họa tiết, chất liệu nền: "Seamless texture of handmade rice paper (giấy dó) with visible fibers, faint gold dust flecks, soft off-white, flat even lighting, top-down".

## Ảnh xem trước
"Website hero section screenshot, desktop 16:9, premium Vietnamese heritage ceramics and tea brand 'Gốm Lam Hà', warm cream background with deep indigo text, large elegant serif headline 'Made by Hand, Slowly' beside a tall photo of an indigo-glazed teapot on dark wood, small red square seal mark, thin top menu (Collection, Craft, Story, Visit), generous whitespace, calm refined mood, no real brand logos."

## Nên tránh
- Nhồi rồng, phượng, chữ thư pháp, chùa cho đủ "chất Á Đông": dễ sai nghĩa và sáo rỗng. Chỉ dùng họa tiết hiểu rõ nguồn.
- Dùng đỏ vàng chói kiểu bảng hiệu Tết; nên đỏ gạch hoặc đỏ son trầm, vàng đồng xỉn.
- Dùng font thư pháp giả chữ Hán cho tiếng Việt; làm lệch dấu và mất tôn trọng văn hóa.
- Chuyển động nhanh, nảy: phá không khí tĩnh; lẫn sang Pop (04).
- Tự bịa lịch sử, năm thành lập, danh hiệu nghệ nhân khi khách hàng không cung cấp.

## Nguồn tham khảo (tra 17/10/2026)
| Website | Link | Học được gì |
|---|---|---|
| Lumen Artspace (phòng tranh sơn mài Việt) | https://www.awwwards.com/sites/lumen-artspace và https://lumen-artspace.webflow.io | Trang Awwwards ghi "Honorable Mention" ngày 02/07/2025, tác giả Dang Nguyen, NMD, Lumen Studio, màu liệt kê #C9B46D. Mã nguồn trang dùng GSAP ScrollTrigger và Lenis đúng bộ cuộn mượt của skill. Chưa xem được ảnh thật: bố cục Cần xác nhận lại |
| Hanoia (nhà sơn mài Việt) | https://hanoia.com | Gọi sơn mài là trung tâm; cấu trúc: sản phẩm bán chạy, nội thất, thời trang, câu chuyện "Thủ công" và "Sáng tạo"; CSS có font Gotham và EB Garamond |
| Ippodo Tea (trà Kyoto từ 1717) | https://www.ippodo-tea.co.jp | Đưa năm thành lập vào tiêu đề trang; menu "về hãng, về trà, đời sống có trà, mua"; CSS dùng yu-mincho cho chữ Nhật. Học: kể di sản qua mục biên tập ngay cạnh cửa hàng |

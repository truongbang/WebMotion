---
so: 15
ten: Thời trang thể nghiệm
nganh: thời trang, nghệ thuật, phụ kiện thiết kế, bộ sưu tập giới hạn, galerie, nhà thiết kế độc lập
tu-khoa: experimental fashion typography, anti-design brutal editorial, kinetic type fashion
---
# 15. Thời trang thể nghiệm

> Gợi ý định hướng, không phải khuôn. Đổi màu theo thương hiệu, pha với style khác nếu hợp sản phẩm.

## Tinh thần
Người xem thấy như lật một tạp chí nghệ thuật in lỗi có chủ ý: chữ rất to, chồng lên ảnh, cắt ngang sản phẩm, lúc thì thầm lúc thì hét. Hợp thời trang và nghệ thuật vì chính chữ cũng là một món đồ thiết kế, không chỉ là chú thích.

## Gợi ý màu
| Bảng | Nền | Bề mặt | Chữ | Nhấn | Hợp khi |
|---|---|---|---|---|---|
| Giấy báo, mực đỏ | #EDEAE2 | #FFFFFF | #111111 (15.7:1 trên nền) | #C9240E (4.7:1 trên nền, chữ trắng trên nút 5.6:1) | Streetwear nghệ thuật, tạp chí, bộ sưu tập chữ ký |
| Đêm acid | #0C0C0C | #1A1A1A | #F2F2F2 (17.5:1) | #C6FF00 (16.5:1, chữ đen trên nút 16.5:1) | Bộ sưu tập giới hạn, drop, giày và phụ kiện |
| Xanh điện | #2433FF | #0F1AA8 | #FFFFFF (7.0:1 trên nền, 12.1:1 trên bề mặt) | #FFE600 (5.5:1) | Thương hiệu trẻ, nghệ sĩ, triển lãm |

## Gợi ý font
| Cặp | Tiêu đề | Nội dung | Ghi chú (tiếng Việt: có/không) |
|---|---|---|---|
| A | Darker Grotesque (900, chữ hẹp cao) | Space Mono | Có tiếng Việt, đã kiểm cả hai; khác Bricolage của thẻ 04 |
| B | Cormorant (nghiêng, mảnh, cỡ cực lớn) | Archivo | Có tiếng Việt. Ghép chữ có chân mảnh với chữ không chân đậm cho tương phản kiểu tạp chí |
| C | Anton (chữ cao, ép) | Familjen Grotesk | Có tiếng Việt (Anton có bộ dấu Việt, nên thử kỹ các dấu chồng trước khi chốt) |

## Bố cục
- Phá lưới có chủ đích: cột 12 nhưng cho tiêu đề tràn ra mép, lệch trái lệch phải, xoay 90 độ ở lề.
- Tiêu đề `clamp(4rem, 14vw, 16rem)`, `line-height: 0.85` (chỉ khi tiêu đề tiếng Anh không dấu; tiêu đề tiếng Việt dùng `line-height` >= 1.1 để không cắt dấu), chồng lên sản phẩm; một phần chữ nằm trước, một phần nằm sau sản phẩm.
- Khoảng trắng không đều: có đoạn sát chữ dày đặc, có đoạn trống gần cả màn hình chỉ để một dòng nhỏ.
- Mục lục kiểu danh sách chữ lớn (hover mới hiện ảnh nhỏ), đánh số 01, 02, 03 cạnh tên sản phẩm.
- Chữ phụ nhỏ dạng mono viết hoa, giãn chữ, đặt dọc mép làm nhãn (mã sản phẩm, năm, chất liệu).

## Chuyển động
- Nhịp giật, ngắt, bất ngờ. Chữ vào bằng `stagger: 0.03` từng ký tự, `ease: "expo.out"`, trượt từ `yPercent: 110` trong khung `overflow: hidden`.
- Marquee chữ chạy ngang, tốc độ và độ nghiêng (`skewX`) theo vận tốc cuộn lấy từ Lenis.
- `ScrollTrigger` pin một khung, `scrub: 0.6`, cho chữ khổng lồ phóng to dần tới khi che hết sản phẩm rồi thu lại.
- Cuộn ngang một dải ảnh bộ sưu tập (`pin: true`, `scrub: 0.6`, `x` âm bằng chiều rộng dải).
- Con trỏ kéo theo một ảnh nhỏ bằng `quickTo` (duration 0.5) khi rê lên mục lục.

## Đưa 3D vào
- Đặt sản phẩm (áo, túi, giày) xoay chậm giữa hai lớp chữ khổng lồ: một lớp chữ nằm sau, một lớp chữ nằm trước và cắt ngang sản phẩm.
- Ánh sáng studio cứng, một đèn chính chếch và một đèn viền; vật liệu vải dùng normal map thô, thêm hiệu ứng dither hoặc halftone lên cảnh 3D bằng post-processing để giống ảnh in.
- Hậu cảnh: các khối đơn sắc phẳng trôi chậm, hoặc lưới dây (wireframe) mờ; tránh hạt sáng lung linh vì làm lẫn sang style công nghệ.

## Hình minh họa
Khuôn prompt TIẾNG ANH, dán thêm vào mọi ảnh để đồng bộ: "editorial fashion photography, hard direct flash, slightly overexposed highlights, 50mm lens, flat colored paper backdrop, visible film grain, off-center crop, high contrast, palette [BRAND COLOR] with black and off-white".
- Hero: "[PRODUCT] on a mannequin or model torso, hard flash, seamless [BRAND COLOR] paper backdrop, product cropped off-center, a lot of empty space, editorial fashion photography, 50mm, film grain, no text".
- Cảnh dùng sản phẩm: "Model wearing [PRODUCT], face partly cropped out, motion blur on one arm, hard flash on a concrete street at night, 35mm, grainy film look, palette [BRAND COLOR] and black".
- Họa tiết, chất liệu nền: "Seamless texture of crumpled newsprint with torn edges, photocopy noise and halftone dots, off-white with [BRAND COLOR] ink smears, flat lay, top-down, even lighting".

## Ảnh xem trước
"Website hero section screenshot, desktop 16:9, experimental fashion brand 'ODD PARADE', off-white newsprint background, gigantic condensed black headline 'WEAR THE NOISE' overlapping a sculptural oversized red-orange puffer jacket product shot cut off by the edge, small mono-type labels on the margins with product codes, thin top menu (Shop, Archive, About, Bag 0), one acid-lime button, grainy flash photography, asymmetrical layout, no real brand logos."

## Nên tránh
- Phá cách cho đẹp mà làm người xem không tìm được nút mua; tên menu và nút mua luôn phải đọc được ở mọi chỗ.
- Dùng quá ba kiểu chữ hoặc quá nhiều hiệu ứng cùng lúc, nhìn ra rối chứ không còn là thể nghiệm.
- Chữ chồng lên ảnh làm tụt tương phản dưới 4.5:1 ở đoạn chữ nhỏ; chỉ cho chữ cỡ lớn che phủ.
- Lẫn sang Pop khối màu (04) khi dùng viền đen dày, bóng cứng; style này thiên về chữ và ảnh, không thiên về nút khối màu.
- Quên bản điện thoại: tiêu đề `vw` quá lớn làm tràn màn hình hẹp.

## Nguồn tham khảo (tra 17/10/2026)
| Website | Link | Học được gì |
|---|---|---|
| MSCHF | https://mschf.com/ | Trang chủ là danh sách chữ dài tên dự án, mỗi tên dẫn tới một trang riêng; font mono riêng `MSCHFSansMono` trong CSS; giọng điệu châm biếm. Học: dùng chữ làm điều hướng chính |
| Vetements | https://www.vetements.com | Trang rất ít: một ảnh lớn, vài đường dẫn chữ; CSS dùng Cormorant Garamond ghép Helvetica đậm. Học: tương phản chữ có chân mảnh với chữ không chân đậm |
| Rick Owens | https://www.rickowens.eu | Menu và tiêu đề viết hoa; ảnh sản phẩm theo dải trượt ngang; mục biên tập (Lamyland, Furniture, Exhibitions) nằm cùng menu mua hàng. Học: trộn nội dung nghệ thuật với bán hàng. Chưa xem được hình thật của trang, màu và bố cục chỉ suy từ cấu trúc chữ: Cần xác nhận lại |

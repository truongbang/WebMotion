# Checklist tự chấm trước khi giao

Chấm sau khi dựng xong, bằng trình duyệt trong app (không cài Playwright, Puppeteer). Mục nào trượt thì sửa rồi chấm lại. Báo người dùng kết quả từng nhóm.

## A. Thẩm mỹ (nhìn ảnh chụp, không đọc code)

| # | Câu hỏi | Đạt khi |
|---|---|---|
| A1 | Nheo mắt nhìn ảnh chụp màn hình: thấy ngay 1 điểm nhấn chính? | Mỗi màn hình có đúng 1 tiêu điểm (sản phẩm hoặc tiêu đề), không 3 thứ tranh nhau |
| A2 | Có màn hình nào chỉ là chữ trên nền trơn? | Không. Mỗi section có ảnh minh họa, sản phẩm 3D, họa tiết hoặc khối màu |
| A3 | Thang cỡ chữ | Gom cỡ chữ vào 4 biến `--s1` tới `--s4` (nhãn, thường, tiêu đề phụ, tiêu đề); tiêu đề lớn hơn chữ thường ít nhất 2.5 lần. Đo bằng JS: gom `getComputedStyle(el).fontSize` của mọi phần tử có chữ |
| A4 | Khoảng cách | Dùng một thang (ví dụ 8, 16, 24, 40, 64, 104); khoảng giữa section lớn hơn hẳn khoảng trong section |
| A5 | Màu | 1 màu nhấn chính, chiếm dưới 10% diện tích. Style khối màu (04, 05, 08, 17) thì tính theo số màu: tối đa 3 màu chính cộng đen hoặc trắng |
| A6 | Có giống trang trước đó em đã làm? | Khác rõ về bố cục hero, font, màu, nhịp chuyển động. Giống thì đổi |
| A7 | Đúng tinh thần thẻ style đã chọn | Đọc lại mục "Tinh thần" và "Nên tránh" của thẻ, không vi phạm |
| A8 | Sản phẩm 3D | Không đè chữ, không lộ viền đen, nhãn không méo ở mặt chính |

## B. Chữ tiếng Việt

| # | Kiểm | Đạt khi |
|---|---|---|
| B1 | Dấu bị cắt | `line-height` tiêu đề >= 1.1; khung trượt chữ có `padding-top:.16em` |
| B2 | Font có tiếng Việt | Mọi chữ có dấu dùng font có subset vietnamese; font không có thì chỉ cho chữ Latin không dấu |
| B3 | Ký tự cấm | Không có dấu gạch dài U+2014 hay gạch en U+2013 trong nội dung (kiểm bằng `grep -nP` với mẫu `[\x{2013}\x{2014}]`) |
| B4 | Ngắt từ | Tiêu đề không vỡ giữa từ; dùng `text-wrap:balance` |

## C. Kỹ thuật

| # | Kiểm | Cách kiểm |
|---|---|---|
| C1 | Không lỗi console | `read_console_messages` onlyErrors |
| C2 | Không tràn ngang ở 375px | `resize_window` preset mobile, chạy `document.documentElement.scrollWidth === clientWidth` |
| C3 | Điện thoại: chữ đọc được trên 3D | Chụp từng section ở 375px; khối chữ đè sản phẩm thì thêm nền mờ (`.over-3d`) hoặc dời sản phẩm |
| C4 | Cuộn mượt | Có Lenis, scrub là số (0.5 tới 0.8), render trong `gsap.ticker` |
| C5 | Preloader không treo | Có đường thoát 5 giây; tab chạy nền vẫn mở được |
| C6 | Reduced motion | Có nhánh `prefers-reduced-motion`: nội dung hiện đủ, không chuyển động lớn |
| C7 | Tương phản | Chữ thường >= 4.5:1, chữ lớn >= 3:1 (WCAG 2.2 AA) |
| C8 | Trọng lượng | Ảnh WebP; tổng ảnh dưới 6 MB; số hạt 3D giảm trên điện thoại |
| C9 | Trả viewport | Chấm xong gọi `resize_window` preset desktop |

## D. Số liệu, pháp lý

- Mọi thông số sản phẩm (dung tích, nồng độ, giá, thành phần) lấy từ nguồn người dùng đưa hoặc chữ in trên sản phẩm; không có thì `Cần xác nhận lại`.
- Đồ uống có cồn: có dòng 18+ và "Đã uống rượu bia, không lái xe".
- Thương hiệu thật không phải của người dùng: ghi chú demo, không deploy.

## E. Mẹo dùng trình duyệt trong app

- Khung trình duyệt bị ẩn thì vòng render dừng: mở pane trước khi chụp.
- Giới hạn khoảng 9 tab: dùng lại tab đang có (`tabs_context`), chỉ tạo tab mới khi cần. Không đóng tab người khác đang dùng.
- Ảnh chụp ở viewport giả lập lớn (1440px) bị thu rất nhỏ, `zoom` chỉ cắt không phóng. Ở khổ desktop, kiểm chi tiết bằng JS: `getBoundingClientRect` (vị trí, chồng lấn), `getComputedStyle` (màu, font, line-height), `document.fonts` (đã tải subset tiếng Việt). Khổ 375x812 thì ảnh chụp đủ rõ.
- Không giả lập được `prefers-reduced-motion`: kiểm nhánh này bằng cách đọc code, hoặc tạm thêm lớp `.rm` vào `html` rồi xem.
- Chụp sau khi trang mở xong (preloader đã gỡ, `window.__opened` là true).

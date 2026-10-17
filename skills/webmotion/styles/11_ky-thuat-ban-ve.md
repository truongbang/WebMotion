---
so: 11
ten: Kỹ thuật bản vẽ blueprint
nganh: Máy móc, thiết bị gia dụng, phụ tùng, dụng cụ, thiết bị điện tử phần cứng
tu-khoa: blueprint technical drawing, exploded view, spec sheet
---
# 11. Kỹ thuật bản vẽ blueprint

> Gợi ý định hướng, không phải khuôn. Đổi màu theo thương hiệu, pha với style khác nếu hợp sản phẩm.

## Tinh thần
Như mở bản vẽ kỹ sư: nét mảnh chính xác, kích thước ghi rõ, mọi bộ phận đều có tên. Người xem thấy sản phẩm được tính toán kỹ, đáng tiền. Hợp máy móc, thiết bị gia dụng, phụ tùng vì khách muốn biết "bên trong có gì" trước khi mua.

## Gợi ý màu
| Bảng | Nền | Bề mặt | Chữ | Nhấn | Hợp khi |
|---|---|---|---|---|---|
| Xanh bản vẽ | #0F3A6B | #164A85 | #F0F6FF | #FFD23F | Máy móc, phụ tùng, công cụ |
| Giấy can | #F4F1E8 | #FFFFFF | #1A2B3C | #C23A1B | Thiết bị gia dụng, nội thất kỹ thuật |
| Xám kỹ thuật | #E9ECEF | #FFFFFF | #1C2127 | #0A5FB4 | Thiết bị điện, công nghiệp nhẹ |

Chữ trên nền từ 10:1 trở lên. Vàng #FFD23F làm màu ghi chú và đường kích thước trên nền xanh (7.9:1). Đường lưới dùng cùng màu chữ ở độ mờ 10 tới 15%.

## Gợi ý font
| Cặp | Tiêu đề | Nội dung | Ghi chú (tiếng Việt: có/không) |
|---|---|---|---|
| 1 | Chakra Petch (600, 700) | IBM Plex Mono (400) cho nhãn, số | Có tiếng Việt cả hai |
| 2 | Barlow Condensed (600, 700) | JetBrains Mono (400) | Có tiếng Việt cả hai, dáng hẹp hợp tiêu đề kỹ thuật |
| 3 | Space Grotesk (500, 700) | Space Mono (400) | Có tiếng Việt cả hai |

Nhãn kích thước, mã bộ phận viết hoa, `letter-spacing: 0.08em`, cỡ 11 tới 13px.

## Bố cục
- Nền lưới ô vuông (CSS `background-image` linear-gradient 24px, đường 1px mờ), thêm lưới đậm mỗi 4 ô.
- Khung viền ngoài như khung bản vẽ A3 với ô tiêu đề góc dưới phải (tên sản phẩm, mã, tỉ lệ, ngày).
- Sản phẩm ở giữa, có đường dẫn (leader line) tới nhãn bộ phận 01, 02, 03; đường kích thước hai đầu mũi tên ghi số đo.
- Tiêu đề `clamp(2.25rem, 6vw, 5.5rem)`, viết hoa, rất ít dòng; bảng thông số kỹ thuật dạng bảng mono, kẻ mảnh.
- Mỗi section là một "tờ bản vẽ" có số: Tờ 01 Tổng quan, Tờ 02 Cấu tạo, Tờ 03 Thông số.

## Chuyển động
- Nhịp chính xác, hơi cơ khí: ease `power2.inOut` hoặc `steps()` cho nhãn nhấp nháy, 0.6 tới 1s.
- Đường nét vẽ dần bằng `strokeDashoffset` (SVG), `scrub: 0.6` theo cuộn, sản phẩm "hiện ra" từ khung dây sang bề mặt đặc.
- Pin section cấu tạo; cuộn để các bộ phận tách ra (explode) lần lượt, `stagger: 0.15`, nhãn xuất hiện sau mỗi bộ phận.
- Số đo đếm lên kiểu máy đo, kèm con trỏ chữ thập (crosshair) theo chuột.
- Hover vào bộ phận: highlight vàng và hiện thông số.

## Đưa 3D vào
- Mô hình sản phẩm tách lớp (exploded view): kéo các chi tiết dọc một trục khi cuộn, ghép lại ở cuối.
- Hai chế độ vật liệu: wireframe hoặc outline xanh mảnh, chuyển sang vật liệu kim loại thật khi tới mục hoàn thiện; ánh sáng key cứng cộng ambient yếu.
- Hậu cảnh: lưới 3D phẳng trên sàn, các vòng đo, mũi tên kích thước dùng đường (Line2) mảnh; không sương, không hạt.

## Hình minh họa
Khuôn prompt TIẾNG ANH:
- Hero: `Technical blueprint-style line drawing of [PRODUCT], exploded isometric view, thin white lines on deep blue cyanotype paper, dimension lines with arrows, numbered callouts, small title block in the corner, fine grid, [BRAND COLOR] used only for one highlighted part, no shading, crisp vector look.`
- Cảnh dùng sản phẩm: `Clean studio photograph of [PRODUCT] on a drafting table beside a technical drawing, rulers and a pencil, top-down 35mm lens, even soft light, cool gray and blue palette with a [BRAND COLOR] accent, precise and orderly.`
- Họa tiết, chất liệu nền: `Seamless engineering graph paper texture, fine light-blue grid lines on cyanotype blue, subtle paper grain, faint registration marks and measurement ticks, very low contrast.`

## Ảnh xem trước
`Website homepage hero section screenshot, desktop 16:9. Blueprint style for a fictional appliance brand "Kelvo Works": deep blue grid background, thin white line drawing of an exploded stand mixer with numbered callouts and dimension arrows, bold condensed uppercase headline "Built Part by Part.", monospace spec labels, top menu (Products, Parts, Specs, Support), a yellow button "View Specs", a title block in the bottom-right corner. No real brand logos.`

## Nên tránh
- Phông xanh với chữ xanh nhạt nhỏ: khó đọc; luôn kiểm tương phản.
- Làm nét bản vẽ giả (nét to, bóng đổ) thay vì nét mảnh đều: mất cảm giác chính xác.
- Đổ đầy chữ tiếng Anh kỹ thuật bịa số liệu: mọi số đo, công suất phải lấy từ tài liệu sản phẩm.
- Lẫn glow neon, chữ phát sáng: trượt sang style tương lai hoặc game.
- Đường lưới quá đậm, đè lên chữ nội dung.

## Nguồn tham khảo (tra ngày 17/10/2026)
| Website | Link | Học được gì |
|---|---|---|
| Framework | https://frame.work | Thực đơn mỗi dòng sản phẩm có Specs, Shop parts, Downloads and guides; ảnh tháo nắp lộ linh kiện; tiêu đề lớn gọn. Đây là hướng "kỹ thuật" nhưng không phải blueprint thuần; phần blueprint nên tự biến tấu |
| Playdate | https://play.date | Thông số nhóm theo gạch đầu dòng (pin, CPU, bộ nhớ, kích thước), kèm tệp mô hình 3D tải về. Trang không có bản vẽ kỹ thuật, dùng để học cách trình bày thông số |
| Teenage Engineering | https://teenage.engineering | Mở được, nhưng nội dung trích ra chỉ có thanh điều hướng; chưa quan sát được thiết kế. Cần xác nhận lại các chi tiết trình bày |

Ghi chú: chưa tìm được site blueprint thuần đã xác minh; chưa thấy giải thưởng thiết kế nào ghi trên các trang nguồn.

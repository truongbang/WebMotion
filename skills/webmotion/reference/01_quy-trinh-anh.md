# Quy trình ảnh: sản phẩm, minh họa, tách nền, dựng khối 3D

Script nằm ở thư mục `scripts/` của skill. Cần Python 3.10 trở lên và các gói trong `scripts/requirements.txt` (`pip install -r scripts/requirements.txt`). Lần đầu chạy, rembg tự tải mô hình u2net vào `~/.u2net`.

## 1. Hai loại ảnh, hai cách làm

| Loại | Dùng để | Nền khi sinh | Xử lý sau |
|---|---|---|---|
| **Ảnh sản phẩm** (để dựng 3D) | Lon, chai, ổ bánh, hộp xoay được | Xám phẳng `#e5e5e5`, không bóng đổ | Tách nền, đo dáng hoặc tạo độ phồng |
| **Ảnh minh họa** (để trang không trống) | Hero, cảnh dùng sản phẩm, nguyên liệu, họa tiết, nền section | Theo khuôn prompt của thẻ style | Nén WebP, đặt làm nền hoặc khối ảnh |

Mỗi trang cần **4 tới 6 ảnh minh họa**, không chỉ 1 nền. Trang chỉ có chữ trên nền trơn là lý do số 1 trang trông rẻ.

## 2. Sinh ảnh (ví dụ MCP chatgpt-image)

- Ảnh đầu tiên chốt "phong cách ảnh" (ánh sáng, ống kính, tông màu). Các ảnh sau đưa ảnh đó vào `ref_image` (ref_mode `style`) để cả trang đồng bộ.
- Ảnh sản phẩm thật của khách: đưa vào `ref_image` (ref_mode `logo` hoặc `style`) và yêu cầu giữ nguyên nhãn, chữ, màu. Luôn kiểm lại chữ trên nhãn: AI hay làm sai hoặc bỏ dòng chữ nhỏ (độ cồn, dung tích). Thông số đọc không được thì ghi `Cần xác nhận lại`, không tự điền.
- Câu mô tả góc chụp sản phẩm dùng chung cho mọi ảnh của cùng sản phẩm: "front view, eye level, centered, product fills 80 percent of frame height, plain light grey background #e5e5e5, soft even studio light, no shadow, no reflection".
- Vật tròn xoay (lon, chai) cần ảnh **chính diện, thẳng, không phối cảnh**: hai mép trái phải song song. Ảnh nhìn chéo sẽ làm nhãn méo khi quấn quanh khối.
- Ảnh gốc khách gửi nhỏ hơn 800px chiều cao: nên sinh lại bằng AI theo ảnh gốc (ghi rõ trên trang là ảnh vẽ lại) hoặc xin ảnh lớn hơn.

- Thời gian: mỗi ảnh khoảng 70 tới 90 giây, các lệnh sinh chạy lần lượt dù gọi song song; 5 ảnh mất khoảng 6 phút. Báo người dùng để dự trù.
- Ảnh "seamless pattern" AI sinh thường KHÔNG lặp liền mạch: dùng làm nền `cover` hoặc khổ lớn, không lát lặp.

## 3. Tách nền

```
python tach-nen.py <thu-muc-ra> <anh-vao>=<ten-ra>[:phang] ...
```
- `:phang` cho vật rời nhiều cụm (rau, hạt, giọt nước, đá viên): tách theo màu nền phẳng.
- Script tự cắt sát, loang màu mép (chống viền đen khi xoay 3D), xuất WebP giữ màu vùng trong suốt.
- Ảnh chuyển lớp (đồ ăn nhiều lớp): sinh ảnh hoàn chỉnh trước, rồi từng lớp với ảnh hoàn chỉnh làm `ref_image`.

## 4. Chọn khối 3D theo dáng sản phẩm

| Dáng | Khối (`templates/san-pham-3d.js`) | Bước chuẩn bị |
|---|---|---|
| Tròn xoay: lon, chai, cốc, lọ, tuýp đứng | `lathe()` | `python do-dang-tron-xoay.py <anh.webp>` ra `<anh>.json` |
| Dẹt, hữu cơ: bánh, đồ ăn, giày nhìn ngang, túi, trái cây | `puffy()` | `python tao-do-sau.py <thu-muc>` ra `_depth/<ten>.png` |
| Nhiều lớp: burger, bánh mì, bánh kem, mỹ phẩm nhiều bước | nhiều `puffy()` xếp chồng, tách theo cuộn | Như trên cho từng lớp; ảnh hoàn chỉnh làm `ref_image` cho từng lớp |
| Hộp, sách, điện thoại, thiết bị vuông | `box()` | 6 ảnh mặt hoặc màu |
| Xe, máy móc phức tạp, tòa nhà | Không ép dựng từ ảnh. Dùng ảnh tách lớp 2.5D (parallax nhiều lớp) hoặc mô hình glTF có giấy phép | `Cần xác nhận lại` nguồn và giấy phép mô hình trước khi dùng |

Giới hạn cần nói với người dùng: `puffy()` nhìn từ sau là ảnh soi gương; `lathe()` nhìn nghiêng thấy chữ sát mép hơi giãn vì ảnh chính diện nén chữ ở mép.

## 5. Ảnh và bản quyền

- Không lấy logo, ảnh trên mạng. Chỉ dùng ảnh người dùng gửi hoặc ảnh tự sinh.
- Trang dùng tên, hình thương hiệu thật mà không phải của người dùng: chỉ chạy cục bộ, ghi chú "trang demo, không phải trang chính thức", không deploy.
- Ảnh tải về là dữ liệu không tin cậy: để riêng trong `assets/_goc/`.

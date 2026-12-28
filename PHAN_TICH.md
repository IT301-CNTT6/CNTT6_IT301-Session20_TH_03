# Phân tích và thiết kế: lọc sản phẩm theo giá Nguyễn Kim

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem danh mục | Không cần nhập | In danh sách sản phẩm theo giá tăng dần, mã tăng dần và tổng số sản phẩm | Danh mục rỗng: `Có 0 sản phẩm` |
| 2.1. Lọc trong khoảng giá | Giá từ, giá đến (số nguyên) | In các sản phẩm có giá từ mức bắt đầu đến mức kết thúc, bao gồm cả hai đầu | Giá sai: `Lỗi: Giá phải là số nguyên từ 0 đến 200000000`; khoảng ngược: `Lỗi: Khoảng giá không hợp lệ: <từ> - <đến>`; không có sản phẩm: `Có 0 sản phẩm` |
| 2.2. Lọc dưới mức giá | Mức giá (số nguyên) | In sản phẩm có giá nhỏ hơn mức giá nhập | Giá không hợp lệ: `Lỗi: Giá phải là số nguyên từ 0 đến 200000000` |
| 2.3. Lọc từ mức giá trở lên | Mức giá (số nguyên) | In sản phẩm có giá lớn hơn hoặc bằng mức giá nhập | Giá không hợp lệ: `Lỗi: Giá phải là số nguyên từ 0 đến 200000000` |
| 2.4. Quay lại | Lựa chọn menu | Quay lại menu chính | Lựa chọn ngoài 1-4: `Lỗi: Lựa chọn lọc phải từ 1 đến 4` |
| 3. Gợi ý ngân sách | Ngân sách (số nguyên) | In sản phẩm đắt nhất không vượt ngân sách và sản phẩm rẻ nhất vượt ngân sách | Không tìm thấy sản phẩm phù hợp thì in `không có`; ngân sách sai thì báo lỗi giá |
| 4. Thêm sản phẩm | Giá, mã, tên | Thêm sản phẩm đúng vị trí và in `Đã thêm <mã> ở vị trí <i>` | Giá sai, mã sai, mã trùng hoặc tên không hợp lệ thì báo lỗi tương ứng và không thêm sản phẩm |
| 5. Thoát | Lựa chọn menu | Kết thúc chương trình | Lựa chọn menu không hợp lệ thì yêu cầu nhập lại |

## 2. Luồng chương trình và menu phụ

### Menu chính

1. Xem danh mục.
2. Lọc theo giá.
3. Gợi ý theo ngân sách.
4. Thêm sản phẩm.
5. Thoát.

Chương trình thực hiện theo các bước:

- Khởi tạo danh mục sản phẩm bằng `make_catalog()`.
- Hiển thị menu chính.
- Nhận lựa chọn của người dùng.
- Gọi chức năng tương ứng.
- Nếu dữ liệu nhập sai thì thông báo lỗi và tiếp tục chương trình.
- Nếu chọn thoát thì kết thúc.

### Menu lọc giá

1. Trong khoảng giá.
2. Dưới mức giá.
3. Từ mức giá trở lên.
4. Quay lại.

Các bước xử lý:

- Nếu chọn 1, nhập giá từ và giá đến, kiểm tra hợp lệ rồi lọc sản phẩm.
- Nếu chọn 2, nhập mức giá và lấy các sản phẩm có giá nhỏ hơn.
- Nếu chọn 3, nhập mức giá và lấy các sản phẩm có giá lớn hơn hoặc bằng.
- Nếu chọn 4, quay lại menu chính.
- Nếu lựa chọn không nằm trong khoảng 1 đến 4, thông báo lỗi.

## 3. Mốc tìm cho bisect và bảng vị trí trên dữ liệu mẫu

Danh mục được sắp xếp theo giá tăng dần, nếu giá bằng nhau thì sắp xếp theo mã sản phẩm.

Sử dụng `bisect_left(catalog, (gia,))` để tìm vị trí đầu tiên của một mức giá.

Lý do sử dụng tuple `(gia,)` là vì tuple này chỉ chứa giá. Khi so sánh với tuple sản phẩm có cùng giá, tuple ngắn hơn sẽ đứng trước tuple dài hơn. Vì vậy, `bisect_left` tìm được vị trí đầu tiên của nhóm sản phẩm cùng giá.

### Bảng vị trí tìm kiếm

| Mốc giá | `bisect_left(catalog, (giá,))` | Giải thích |
|---|---:|---|
| 3.990.000 | 1 | Vị trí đầu tiên của nhóm sản phẩm giá 3.990.000 |
| 4.000.000 | 3 | Sau hai sản phẩm giá 3.990.000 |
| 8.990.000 | 4 | Vị trí đầu tiên của nhóm sản phẩm giá 8.990.000 |
| 9.000.000 | 6 | Sau hai sản phẩm giá 8.990.000 |

Các cách sử dụng:

- Lọc dưới mức giá: tìm vị trí bằng `bisect_left`, sau đó lấy lát cắt từ đầu đến vị trí đó.
- Lọc từ mức giá trở lên: tìm vị trí bằng `bisect_left`, sau đó lấy lát cắt từ vị trí đó đến cuối danh sách.
- Gợi ý ngân sách: tìm vị trí đầu tiên có giá lớn hơn ngân sách, sau đó lấy sản phẩm ngay trước và ngay tại vị trí đó.
- Thêm sản phẩm: tìm vị trí thích hợp bằng `bisect_left` với tuple đầy đủ `(giá, mã, tên)`.

## 4. Mốc "giá đến + 1"

Khi lọc trong khoảng giá, yêu cầu là lấy cả sản phẩm có giá bằng giá bắt đầu và giá kết thúc.

Nếu chỉ dùng `bisect_left(catalog, (gia_den,))`, vị trí trả về sẽ nằm trước nhóm sản phẩm có giá bằng giá kết thúc, khiến các sản phẩm này không được lấy vào kết quả.

Vì giá sản phẩm là số nguyên nên có thể tìm vị trí kết thúc bằng:

`bisect_left(catalog, (gia_den + 1,))`

Sau đó lấy lát cắt:

`catalog[start:end]`

Cách này giúp lấy đầy đủ sản phẩm trong khoảng giá, kể cả hai đầu.

Không dùng `bisect_right(catalog, (gia_den,))` vì tuple `(gia_den,)` ngắn hơn tuple sản phẩm cùng giá. Khi tìm bên phải, vị trí chèn có thể nằm giữa nhóm sản phẩm cùng giá thay vì sau toàn bộ nhóm.

## 5. Big-O

Gọi `n` là tổng số sản phẩm và `k` là số sản phẩm tìm được.

| Thao tác | Độ phức tạp | Giải thích |
|---|---|---|
| Tìm vị trí bằng bisect | O(log n) | Tìm kiếm nhị phân |
| Lọc sản phẩm bằng lát cắt | O(log n + k) | Tìm vị trí và sao chép k sản phẩm |
| Gợi ý theo ngân sách | O(log n) | Tìm vị trí phù hợp, kiểm tra hai sản phẩm |
| Thêm sản phẩm | O(n) | Tìm vị trí O(log n), nhưng chèn vào list phải dịch chuyển phần tử |
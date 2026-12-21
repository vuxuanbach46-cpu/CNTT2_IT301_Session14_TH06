# PHÂN TÍCH VÀ THIẾT KẾ: GIỎ HÀNG HASAKI

## 1. Input / Output

**Quy tắc dữ liệu đầu vào:**

- SKU có độ dài từ 4 đến 10 ký tự, chỉ chứa chữ cái tiếng Anh và chữ số.
- SKU không phân biệt chữ hoa, chữ thường. Khi lưu vào giỏ, SKU được chuyển thành chữ in hoa.
- Số lượng phải là số nguyên từ 1 đến 50.
- Nếu SKU đã tồn tại, số lượng mới được cộng vào số lượng cũ.
- Tổng số lượng của một SKU không được vượt quá 50.
- Thứ tự sản phẩm trong giỏ được giữ theo lần xuất hiện đầu tiên.

## 2. Luồng chương trình

### 2.1. Luồng hoạt động tổng quát

1. Khởi tạo giỏ hàng với hai sản phẩm ban đầu:
   - `SRM0101`: 2 sản phẩm.
   - `TONER22`: 1 sản phẩm.
2. Hiển thị menu chức năng.
3. Nhận lựa chọn từ người dùng.
4. Kiểm tra lựa chọn và thực hiện chức năng tương ứng.
5. Nếu dữ liệu không hợp lệ, hiển thị thông báo lỗi và tiếp tục vòng lặp.
6. Nếu người dùng chọn chức năng 6, kết thúc chương trình.

### 2.2. Luồng xử lý từng chức năng

**Chức năng 1 – Xem giỏ hàng**

- Kiểm tra giỏ hàng có rỗng hay không.
- Nếu rỗng, thông báo giỏ hàng trống.
- Nếu không rỗng, duyệt các cặp khóa – giá trị trong dict.
- Hiển thị SKU và số lượng tương ứng.

**Chức năng 2 – Thêm sản phẩm**

- Nhận chuỗi sản phẩm từ người dùng.
- Hàm `parse_line()` kiểm tra định dạng và tách SKU, số lượng.
- Chuẩn hóa SKU thành chữ in hoa.
- Hàm `add_item()` lấy số lượng hiện tại bằng `cart.get()`.
- Tính tổng số lượng mới.
- Nếu tổng vượt quá 50, phát sinh lỗi.
- Nếu hợp lệ, cập nhật số lượng vào dict.

**Chức năng 3 – Bỏ sản phẩm**

- Nhận SKU cần xóa.
- Chuẩn hóa SKU thành chữ in hoa.
- Kiểm tra SKU có tồn tại trong giỏ hay không.
- Nếu không tồn tại, phát sinh lỗi.
- Nếu tồn tại, lấy số lượng hiện tại, sau đó xóa SKU khỏi dict.

**Chức năng 4 – Dán nhiều dòng sản phẩm**

- Nhận chuỗi chứa nhiều sản phẩm, phân cách bằng dấu `;`.
- Tách chuỗi thành danh sách các dòng.
- Tạo một bản sao giỏ hàng bằng `cart.copy()`.
- Lần lượt kiểm tra và thêm từng dòng vào giỏ tạm.
- Nếu có bất kỳ dòng nào không hợp lệ, phát sinh lỗi và không thay đổi giỏ hàng ban đầu.
- Nếu tất cả đều hợp lệ, cập nhật giỏ hàng thật bằng `clear()` và `update()`.

Cách xử lý bằng giỏ hàng tạm giúp đảm bảo tính nguyên tử: hoặc tất cả sản phẩm được thêm thành công, hoặc không có thay đổi nào được thực hiện.

**Chức năng 5 – Đo bộ nhớ**

- Tạo danh sách SKU với số lượng phần tử lần lượt là 1.000, 10.000 và 100.000.
- Tạo ba cấu trúc dữ liệu: list, set và dict.
- Sử dụng `sys.getsizeof()` để đo kích thước của từng cấu trúc.
- In kết quả thành bảng để so sánh.

**Chức năng 6 – Thoát chương trình**

- In thông báo thoát.
- Sử dụng `break` để kết thúc vòng lặp menu.

### 2.3. Độ phức tạp thuật toán

Gọi n là số lượng sản phẩm khác nhau trong giỏ hàng, m là số dòng sản phẩm được dán vào.

| Thao tác       | Độ phức tạp trung bình | Giải thích                                          |
| -------------- | ---------------------- | --------------------------------------------------- |
| Xem giỏ hàng   | O(n)                   | Phải duyệt qua toàn bộ sản phẩm.                    |
| Thêm sản phẩm  | O(1)                   | Dict tra cứu và cập nhật theo khóa trung bình O(1). |
| Bỏ sản phẩm    | O(1)                   | Dict tìm kiếm và xóa theo khóa trung bình O(1).     |
| Dán nhiều dòng | O(m) trung bình        | Xử lý từng dòng, mỗi thao tác dict trung bình O(1). |
| Đo bộ nhớ      | O(n)                   | Cần tạo các cấu trúc dữ liệu chứa n phần tử.        |

Lưu ý: Các thao tác trên dict có độ phức tạp trung bình O(1), nhưng trong trường hợp xấu nhất có thể đạt O(n).

## 3. Số đo bộ nhớ trên máy của bạn

Chương trình sử dụng hàm `sys.getsizeof()` để đo kích thước vùng chứa của list, set và dict.

Kết quả cần được lấy trực tiếp từ máy tính đang chạy chương trình Python.

|       n |  list (byte) |   set (byte) |  dict (byte) |
| ------: | -----------: | -----------: | -----------: |
|   1.000 | Điền kết quả | Điền kết quả | Điền kết quả |
|  10.000 | Điền kết quả | Điền kết quả | Điền kết quả |
| 100.000 | Điền kết quả | Điền kết quả | Điền kết quả |

**Cách lấy số liệu:**

1. Chạy chương trình bằng lệnh `py main.py`.
2. Chọn chức năng `5. Đo bộ nhớ list, set, dict`.
3. Sao chép các kết quả hiển thị vào bảng trên.

**Lưu ý:** `sys.getsizeof()` chỉ đo kích thước trực tiếp của đối tượng chứa, không tính toàn bộ bộ nhớ của các đối tượng con như chuỗi SKU được lưu bên trong.

## 4. Dict so với list các cặp

Có thể lưu giỏ hàng bằng hai cách:

**Cách 1: Sử dụng dict**

```python
cart = {
    "SRM0101": 2,
    "TONER22": 1
}
```

Trong đó:

- Key là mã sản phẩm (SKU).
- Value là số lượng sản phẩm.

**Cách 2: Sử dụng list các cặp**

```python
cart = [
    ["SRM0101", 2],
    ["TONER22", 1]
]
```

So sánh hai cách lưu trữ:

| Tiêu chí              | Dict                                              | List các cặp                                     |
| --------------------- | ------------------------------------------------- | ------------------------------------------------ |
| Tìm sản phẩm theo SKU | Trung bình O(1)                                   | O(n)                                             |
| Thêm sản phẩm mới     | Trung bình O(1)                                   | O(1) nếu thêm cuối danh sách                     |
| Cập nhật số lượng     | Trung bình O(1)                                   | O(n) do phải tìm SKU                             |
| Xóa sản phẩm theo SKU | Trung bình O(1)                                   | O(n) do phải tìm vị trí                          |
| Giữ thứ tự thêm       | Có                                                | Có                                               |
| Tránh trùng SKU       | Tự động đảm bảo khóa duy nhất                     | Phải tự kiểm tra                                 |
| Bộ nhớ                | Thường tốn nhiều hơn list trong một số trường hợp | Có thể tiết kiệm hơn tùy dữ liệu và cách cài đặt |

**Kết luận:**

Đối với bài toán giỏ hàng Hasaki, dict phù hợp hơn list các cặp vì mỗi sản phẩm được xác định bằng SKU duy nhất. Khi cần tìm kiếm, thêm, cập nhật hoặc xóa sản phẩm theo SKU, dict có độ phức tạp trung bình O(1), trong khi list các cặp thường cần O(n) để tìm sản phẩm.

Ngoài ra, dict trong Python duy trì thứ tự thêm khóa, đáp ứng yêu cầu giữ thứ tự sản phẩm xuất hiện lần đầu trong giỏ hàng.

## 5. Đánh đổi bộ nhớ và tốc độ

Dict sử dụng bảng băm (hash table) để lưu trữ dữ liệu. Nhờ đó, việc tìm kiếm, thêm và xóa phần tử theo khóa thường có độ phức tạp trung bình O(1).

Tuy nhiên, dict cần thêm bộ nhớ để quản lý bảng băm, lưu khóa và giá trị, cũng như duy trì cấu trúc dữ liệu bên trong. Vì vậy, dung lượng bộ nhớ của dict thường lớn hơn list khi so sánh với cùng số lượng phần tử trong một số trường hợp.

Trong khi đó, list lưu trữ các tham chiếu đến phần tử theo vị trí liên tiếp. List có thể tiết kiệm bộ nhớ hơn, nhưng nếu cần tìm một SKU bất kỳ thì phải duyệt lần lượt các phần tử, có độ phức tạp O(n).

Set cũng sử dụng bảng băm nên có khả năng kiểm tra sự tồn tại của phần tử trung bình O(1). Tuy nhiên, set chỉ lưu các phần tử duy nhất, không lưu trực tiếp số lượng sản phẩm tương ứng như dict.

**Đánh đổi:**

- Dict: Tốn thêm bộ nhớ nhưng tốc độ tìm kiếm, cập nhật và xóa theo SKU nhanh.
- List: Có thể tiết kiệm bộ nhớ nhưng tìm kiếm theo SKU chậm hơn khi số lượng phần tử lớn.
- Set: Phù hợp để lưu tập hợp SKU duy nhất và kiểm tra sự tồn tại, nhưng không phù hợp để lưu số lượng sản phẩm.

**Kết luận cuối cùng:**

Đối với giỏ hàng Hasaki, ưu tiên tốc độ tìm kiếm và cập nhật sản phẩm là quan trọng hơn việc tiết kiệm một phần bộ nhớ. Vì vậy, sử dụng dict là lựa chọn phù hợp. Cấu trúc này giúp chương trình xử lý tốt khi số lượng sản phẩm tăng lên, đồng thời đảm bảo mỗi SKU chỉ xuất hiện một lần và giữ được thứ tự thêm sản phẩm.

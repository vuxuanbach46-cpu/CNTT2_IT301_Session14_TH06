"""Giỏ hàng Hasaki: gộp sản phẩm trùng, giữ thứ tự thêm, đo bộ nhớ list, set, dict."""

import sys
import re


def parse_line(text):

    # Loại bỏ khoảng trắng ở đầu và cuối dòng.
    text = text.strip()

    # Kiểm tra định dạng SKU x số lượng.
    pattern = r"^([a-zA-Z0-9]{4,10})\s*x\s*(\d+)$"

    match = re.fullmatch(pattern, text)

    # Sai định dạng.
    if not match:
        raise ValueError(f"Dòng sản phẩm sai dạng: {text}")

    # Chuẩn hóa SKU.
    sku = match.group(1).upper()

    # Chuyển số lượng sang kiểu int.
    quantity = int(match.group(2))

    # Kiểm tra giới hạn số lượng.
    if quantity < 1 or quantity > 50:
        raise ValueError(f"Dòng sản phẩm sai dạng: {text}")

    return sku, quantity


def add_item(cart, text):

    # Phân tích và kiểm tra dòng sản phẩm.
    sku, quantity = parse_line(text)

    # Lấy số lượng hiện tại.
    # Nếu SKU chưa tồn tại thì mặc định bằng 0.
    old_quantity = cart.get(sku, 0)

    # Tính tổng số lượng sau khi thêm.
    new_quantity = old_quantity + quantity

    # Không cho phép vượt quá 50 sản phẩm.
    if new_quantity > 50:
        raise ValueError(f"Mỗi sản phẩm tối đa 50 cái: {sku}")

    # Cập nhật dict.
    # Nếu khóa đã tồn tại, vị trí của khóa không thay đổi.
    # Nếu khóa chưa tồn tại, khóa được thêm vào cuối dict.
    cart[sku] = new_quantity

    return sku, new_quantity


def remove_item(cart, sku_text):

    # Chuẩn hóa SKU về chữ in hoa.
    sku = sku_text.strip().upper()

    # Kiểm tra sản phẩm có tồn tại không.
    if sku not in cart:
        raise ValueError(f"Giỏ không có {sku}")

    # Lấy số lượng trước khi xóa.
    quantity = cart[sku]

    # Xóa sản phẩm khỏi dict.
    del cart[sku]

    return quantity


def merge_lines(cart, pasted):

    # Tách chuỗi thành từng dòng sản phẩm.
    lines = pasted.split(";")

    # Tạo giỏ hàng tạm từ giỏ hiện tại.
    # dict.copy() giữ nguyên thứ tự các khóa.
    temp_cart = cart.copy()

    # Duyệt từng dòng và xử lý trên giỏ tạm.
    for line in lines:
        add_item(temp_cart, line)

    # Chỉ đến đây khi tất cả các dòng đều hợp lệ.
    # Cập nhật giỏ thật một lần duy nhất.
    cart.clear()
    cart.update(temp_cart)

    return len(lines)


def memory_report(sizes):

    results = []

    for n in sizes:

        # Tạo n SKU khác nhau.
        # SKU có dạng SKU0000001, SKU0000002,...
        skus = [f"SKU{i:07d}" for i in range(n)]

        # Tạo ba cấu trúc dữ liệu.
        list_data = list(skus)
        set_data = set(skus)

        # Dict lưu SKU -> số lượng.
        dict_data = {sku: 1 for sku in skus}

        # Đo riêng kích thước vùng chứa.
        list_size = sys.getsizeof(list_data)
        set_size = sys.getsizeof(set_data)
        dict_size = sys.getsizeof(dict_data)

        # Lưu kết quả.
        results.append((n, list_size, set_size, dict_size))

    return results

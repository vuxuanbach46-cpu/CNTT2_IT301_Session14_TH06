"""Chương trình menu dòng lệnh giỏ hàng Hasaki. Chạy: python main.py"""

from gio_hang import add_item, remove_item, merge_lines, memory_report

SIZES = (1000, 10000, 100000)


def show_menu():
    """Có sẵn. In menu chính."""

    print()
    print("===== HASAKI - GIỎ HÀNG =====")
    print("1. Xem giỏ")
    print("2. Thêm sản phẩm")
    print("3. Bỏ sản phẩm")
    print("4. Dán nhiều dòng từ bảng tính")
    print("5. Đo bộ nhớ list, set, dict")
    print("6. Thoát")


def main():
    """
    Vòng lặp menu chính.

    Chương trình tiếp tục chạy khi có lỗi dữ liệu.
    Chỉ kết thúc khi người dùng chọn chức năng 6.
    """

    cart = {"SRM0101": 2, "TONER22": 1}

    while True:

        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        try:

            if choice == "1":

                if not cart:
                    print("Giỏ hàng trống.")
                else:
                    # Tạo danh sách hiển thị theo thứ tự trong dict.
                    items = [f"{sku} x{quantity}" for sku, quantity in cart.items()]

                    print(", ".join(items))
            elif choice == "2":

                text = input("Sản phẩm: ")

                # Gọi hàm nghiệp vụ.
                sku, quantity = add_item(cart, text)

                print(f"Giỏ có {sku} x{quantity}.")
            elif choice == "3":
                sku = input("SKU cần bỏ: ")

                # Gọi hàm xóa sản phẩm.
                quantity = remove_item(cart, sku)

                # In thông báo theo đúng yêu cầu kiểm tra.
                print(f"Đã bỏ {quantity} sản phẩm.")

            elif choice == "4":

                pasted = input("Các dòng sản phẩm: ")

                # Gộp các dòng sản phẩm vào giỏ.
                count = merge_lines(cart, pasted)

                # Đếm số SKU khác nhau hiện có trong giỏ.
                total_products = len(cart)

                # In đúng thông báo mà bộ kiểm tra yêu cầu.
                print(f"Đã gộp {count} dòng. " f"Giỏ có {total_products} sản phẩm.")

            elif choice == "5":

                results = memory_report(SIZES)

                # In tiêu đề bảng.
                print("n | list (byte) | set (byte) | dict (byte)")

                # In từng dòng kết quả.
                for n, list_size, set_size, dict_size in results:
                    print(f"{n} | {list_size} | " f"{set_size} | {dict_size}")
            elif choice == "6":

                print("Đã lưu giỏ hàng. Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")
        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()

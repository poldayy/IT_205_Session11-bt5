# Sử dụng List chứa Dictionary để lưu thông tin sản phẩm
# Sử dụng while để xây dựng menu quản lý
# Sử dụng for để tìm kiếm sản phẩm theo mã
# Sử dụng strip() và upper() để chuẩn hóa mã sản phẩm
# Sử dụng isdigit() để kiểm tra dữ liệu số hợp lệ
# Sử dụng Dictionary để cập nhật tồn kho, số lượng bán, đổi trả và giảm giá
# Sử dụng if/elif/else để xử lý các nghiệp vụ bán hàng
# Sử dụng công thức giảm giá để tính tiền thanh toán và hoàn tiền
# Sử dụng break để thoát chương trình

product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5,
        "returned": 1,
        "discount": 0
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3,
        "returned": 0,
        "discount": 10
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7,
        "returned": 1,
        "discount": 15
    }
]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ GIAO DỊCH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Xử lý đổi trả sản phẩm")
    print("4. Áp dụng giảm giá cho sản phẩm")
    print("5. Nhập thêm hàng vào kho cửa hàng")
    print("6. Thoát chương trình")

    choice = input("Nhập lựa chọn: ")

    # Chức năng 1
    if choice == "1":

        if len(product_list) == 0:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("\nDanh sách sản phẩm hiện tại:")

            for i in range(len(product_list)):
                product = product_list[i]

                if product["quantity"] == 0:
                    status = "Hết hàng"
                elif product["quantity"] <= 5:
                    status = "Sắp hết hàng"
                else:
                    status = "Còn hàng"

                print(
                    f"{i+1}. Mã SP: {product['product_id']} | "
                    f"Tên: {product['product_name']} | "
                    f"Giá: {product['price']} | "
                    f"Tồn kho: {product['quantity']} | "
                    f"Đã bán: {product['sold']} | "
                    f"Đổi trả: {product['returned']} | "
                    f"Giảm giá: {product['discount']}% | "
                    f"Trạng thái: {status}"
                )

    # Chức năng 2
    elif choice == "2":

        product_id = input(
            "Nhập mã sản phẩm khách muốn mua: "
        ).strip().upper()

        found = False

        for product in product_list:

            if product["product_id"] == product_id:

                found = True

                buy_quantity = input(
                    "Nhập số lượng khách mua: "
                )

                if not buy_quantity.isdigit():
                    print("Số lượng mua không hợp lệ")
                    break

                buy_quantity = int(buy_quantity)

                if buy_quantity <= 0:
                    print("Số lượng mua không hợp lệ")

                elif buy_quantity > product["quantity"]:
                    print("Số lượng trong kho không đủ để bán")

                else:
                    discount_price = product["price"] * (
                        100 - product["discount"]
                    ) / 100

                    total_price = discount_price * buy_quantity

                    product["quantity"] -= buy_quantity
                    product["sold"] += buy_quantity

                    print("Bán hàng thành công!")
                    print("Tổng tiền khách thanh toán:",
                          int(total_price), "VNĐ")

                break

        if found == False:
            print("Không tìm thấy sản phẩm cần bán")

    # Chức năng 3
    elif choice == "3":

        product_id = input(
            "Nhập mã sản phẩm khách muốn đổi/trả: "
        ).strip().upper()

        found = False

        for product in product_list:

            if product["product_id"] == product_id:

                found = True

                return_quantity = input(
                    "Nhập số lượng đổi/trả: "
                )

                if not return_quantity.isdigit():
                    print("Số lượng đổi/trả không hợp lệ")
                    break

                return_quantity = int(return_quantity)

                if return_quantity <= 0:
                    print("Số lượng đổi/trả không hợp lệ")

                elif return_quantity > product["sold"]:
                    print("Số lượng đổi/trả không được vượt quá số lượng đã bán")

                else:
                    discount_price = product["price"] * (
                        100 - product["discount"]
                    ) / 100

                    refund_money = discount_price * return_quantity

                    product["sold"] -= return_quantity
                    product["quantity"] += return_quantity
                    product["returned"] += return_quantity

                    print("Xử lý đổi trả thành công!")
                    print("Số tiền hoàn lại:",
                          int(refund_money), "VNĐ")

                break

        if found == False:
            print("Không tìm thấy sản phẩm cần đổi trả")

    # Chức năng 4
    elif choice == "4":

        product_id = input(
            "Nhập mã sản phẩm cần áp dụng giảm giá: "
        ).strip().upper()

        found = False

        for product in product_list:

            if product["product_id"] == product_id:

                found = True

                discount = input(
                    "Nhập phần trăm giảm giá: "
                )

                if not discount.isdigit():
                    print("Phần trăm giảm giá không hợp lệ")
                    break

                discount = int(discount)

                if discount < 0 or discount > 70:
                    print("Phần trăm giảm giá không hợp lệ")
                else:
                    product["discount"] = discount
                    print("Cập nhật giảm giá thành công!")

                break

        if found == False:
            print("Không tìm thấy sản phẩm cần áp dụng giảm giá")

    # Chức năng 5
    elif choice == "5":

        product_id = input(
            "Nhập mã sản phẩm cần nhập thêm: "
        ).strip().upper()

        found = False

        for product in product_list:

            if product["product_id"] == product_id:

                found = True

                import_quantity = input(
                    "Nhập số lượng nhập thêm: "
                )

                if not import_quantity.isdigit():
                    print("Số lượng nhập kho không hợp lệ")
                    break

                import_quantity = int(import_quantity)

                if import_quantity <= 0:
                    print("Số lượng nhập kho không hợp lệ")
                else:
                    product["quantity"] += import_quantity
                    print("Nhập kho thành công!")

                break

        if found == False:
            print("Không tìm thấy sản phẩm cần nhập kho")

    # Chức năng 6
    elif choice == "6":
        print("Thoát chương trình.")
        break

    # Menu không hợp lệ
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7
    }
]

def normalize_product_id(product_id):
    return product_id.strip().upper()

def find_product(product_id):
    for product in product_list:
        if product["product_id"] == product_id:
            return product
    return None

def input_positive_number(message):
    try:
        value = int(input(message))
        if value <= 0:
            return None
        return value
    except ValueError:
        return None

def show_products():
    if not product_list:
        print("Danh sách sản phẩm hiện đang trống.")
        return

    print("\nDanh sách sản phẩm hiện tại:")

    for index, product in enumerate(product_list, start=1):
        if product["quantity"] == 0:
            status = "Hết hàng"
        elif product["quantity"] <= 5:
            status = "Sắp hết hàng"
        else:
            status = "Còn hàng"

        print(
            f"{index}. Mã SP: {product['product_id']} | "
            f"Tên: {product['product_name']} | "
            f"Giá: {product['price']} | "
            f"Tồn kho: {product['quantity']} | "
            f"Đã bán: {product['sold']} | "
            f"Trạng thái: {status}"
        )

while True:
    print("\n===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Nhập thêm hàng vào kho")
    print("4. Xem báo cáo doanh thu")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn: ").strip()

    if choice == "1":
        show_products()
    elif choice == "5":
        print("Thoát chương trình.")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
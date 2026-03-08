from product_crud import *

while True:

    print("""
========= QUẢN LÝ CỬA HÀNG THỜI TRANG =========

1. Thêm loại sản phẩm
2. Xem loại sản phẩm
3. Thêm sản phẩm
4. Xem sản phẩm
5. Cập nhật giá
6. Xóa sản phẩm
7. Thoát
""")

    choice = input("Chọn chức năng: ")

    if choice == "1":
        name = input("Tên loại sản phẩm: ")
        add_category(name)

    elif choice == "2":
        show_category()

    elif choice == "3":

        name = input("Tên sản phẩm: ")

        show_category()
        category_id = int(input("Chọn category ID: "))

        price = float(input("Giá: "))
        quantity = int(input("Số lượng: "))
        size = input("Size: ")

        add_product(name, category_id, price, quantity, size)

    elif choice == "4":
        show_products()

    elif choice == "5":
        product_id = int(input("Nhập ID sản phẩm: "))
        new_price = float(input("Giá mới: "))

        update_price(product_id, new_price)

    elif choice == "6":
        product_id = int(input("Nhập ID cần xóa: "))
        delete_product(product_id)

    elif choice == "7":
        print("Thoát chương trình")
        break

from connect_db import connect



def add_category(name):
    db = connect()
    cursor = db.cursor()

    sql = "INSERT INTO product_category(category_name) VALUES (%s)"
    val = (name,)

    cursor.execute(sql, val)
    db.commit()

    print("Thêm loại sản phẩm thành công")



def show_category():
    db = connect()
    cursor = db.cursor()

    cursor.execute("SELECT * FROM product_category")

    print("\nDanh sách loại sản phẩm:")
    for row in cursor.fetchall():
        print(f"{row[0]} - {row[1]}")



def add_product(name, category_id, price, quantity, size):
    db = connect()
    cursor = db.cursor()

    sql = """
    INSERT INTO products(product_name, category_id, price, quantity, size)
    VALUES (%s,%s,%s,%s,%s)
    """

    val = (name, category_id, price, quantity, size)

    cursor.execute(sql, val)
    db.commit()

    print("Thêm sản phẩm thành công")



def show_products():
    db = connect()
    cursor = db.cursor()

    sql = """
    SELECT p.product_id, p.product_name, c.category_name, p.price, p.quantity, p.size
    FROM products p
    JOIN product_category c ON p.category_id = c.category_id
    """

    cursor.execute(sql)

    print("\nDanh sách sản phẩm:")
    for row in cursor.fetchall():
        print(row)



def update_price(product_id, new_price):
    db = connect()
    cursor = db.cursor()

    sql = "UPDATE products SET price = %s WHERE product_id = %s"
    val = (new_price, product_id)

    cursor.execute(sql, val)
    db.commit()

    print("Cập nhật giá thành công")



def delete_product(product_id):
    db = connect()
    cursor = db.cursor()

    sql = "DELETE FROM products WHERE product_id = %s"
    val = (product_id,)

    cursor.execute(sql, val)
    db.commit()

    print("Xóa sản phẩm thành công")

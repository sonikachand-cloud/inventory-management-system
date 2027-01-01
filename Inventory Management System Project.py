import os
import pymysql

def get_connection():
    return pymysql.connect(
        host="localhost",
        user="root",          
        password=os.environ.get("DB_PASSWORD"),  
        database="cli_store"
    )

def setup_database():
    conn = pymysql.connect(host="localhost",
        user="root", password=os.environ.get("DB_PASSWORD"),)
    cursor=conn.cursor()
    cursor.execute("CREATE DATABASE IF NOT EXISTS cli_store")
    conn.close()

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            quantity INT NOT NULL,
            price DECIMAL(10, 2) NOT NULL
        )
    """)
    conn.commit()
    conn.close()

def add_product():
    name = input("Product name: ")
    qty = int(input("Quantity: "))
    price = float(input("Price: "))
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO products (name, quantity, price) VALUES (%s, %s, %s)", (name, qty, price))
    conn.commit()
    print(f"Added '{name}' successfully.\n")
    conn.close()

def view_products():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM products")
    rows = cursor.fetchall()
    print("-----------------------------")
    print(" INVENTORY MANAGEMENT SYSTEM")
    for row in rows:
        print(f"ID: {row[0]} | Name: {row[1]} | Qty: {row[2]} | Price: ₹{row[3]}")
    print("-----------------------------\n")
    conn.close()

def update_stock():
    prod_id = int(input("Enter Product ID to update: "))
    new_qty = int(input("Enter new quantity: "))
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE products SET quantity = %s WHERE id = %s", (new_qty, prod_id))
    conn.commit()
    print("Stock updated.\n")
    conn.close()

def delete_product():
    prod_id = int(input("Enter Product ID to delete: "))
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM products WHERE id = %s", (prod_id,))
    conn.commit()
    print("Product deleted.\n")
    conn.close()

def main():
    setup_database()
    while True:
        print("-----------------------------")
        print(" INVENTORY MANAGEMENT SYSTEM")
        print("-----------------------------")
        print("1. Add Product","\n2. View Inventory"
,"\n3. Update Stock","\n4. Delete Product",
              "\n5. Exit")
        choice = input("Choose an option: ")
        if choice == "1": add_product()
        elif choice == "2": view_products()
        elif choice == "3": update_stock()
        elif choice == "4": delete_product()
        elif choice == "5": exit()
        else: print("Invalid choice.\n")

main()

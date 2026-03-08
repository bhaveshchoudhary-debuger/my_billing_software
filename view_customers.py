import sqlite3

def view_all_customers():
    conn = sqlite3.connect("goldsmith.db")
    cursor = conn.cursor()


    cursor.execute("""
        SELECT customer_id, customer_name, cash_due, gold_due
        FROM customers
        ORDER BY customer_name
    """)

    customers = cursor.fetchall()
    conn.close()

    if not customers:
        print("❌ No customers found.")
        return

    print("\n📋 CUSTOMER LIST")
    print("-" * 50)

    for c in customers:
        print(f"ID: {c[0]} | Name: {c[1]} | Cash Due: ₹{c[2]} | Gold Due: {c[3]} g")

def search_customer():
    name = input("Enter customer name to search: ").strip()

    conn = sqlite3.connect("goldsmith.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT customer_id, customer_name, cash_due, gold_due
        FROM customers
        WHERE LOWER(customer_name) = LOWER(?)
    """, (name,))

    customer = cursor.fetchone()
    conn.close()

    if customer:
        print("\n✅ Customer Found:")
        print(f"ID: {customer[0]}")
        print(f"Name: {customer[1]}")
        print(f"Cash Due: ₹{customer[2]}")
        print(f"Gold Due: {customer[3]} g")
    else:
        print("❌ Customer not found.")

# -----------------------------
# MENU
# -----------------------------
print("\n1. View All Customers")
print("2. Search Customer")

choice = input("Choose an option (1/2): ")

if choice == "1":
    view_all_customers()
elif choice == "2":
    search_customer()
else:
    print("❌ Invalid choice")
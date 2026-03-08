import sqlite3

def add_or_update_customer():
    conn = sqlite3.connect("goldsmith.db")
    cursor = conn.cursor()

    print("\n===== ADD / UPDATE CUSTOMER =====\n")

    name = input("Customer name: ").strip()
    if not name:
        print("❌ Name required")
        return

    cash_due = float(input("Cash due (₹): "))
    gold_due = float(input("Gold due (g): "))

    # Check customer exists
    cursor.execute(
        "SELECT customer_id FROM customers WHERE customer_name = ?",
        (name,)
    )
    row = cursor.fetchone()

    if row:
        # UPDATE
        cursor.execute("""
            UPDATE customers
            SET cash_due = ?, gold_due = ?
            WHERE customer_name = ?
        """, (cash_due, gold_due, name))

        print("✅ Customer updated successfully")

    else:
        # INSERT
        cursor.execute("""
            INSERT INTO customers (customer_name, cash_due, gold_due)
            VALUES (?, ?, ?)
        """, (name, cash_due, gold_due))

        print("✅ Customer added successfully")

    conn.commit()
    conn.close()

    print("\n==============================\n")


if __name__ == "__main__":
    add_or_update_customer()
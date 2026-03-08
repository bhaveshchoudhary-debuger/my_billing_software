import sqlite3

# ===============================
# GOLD SMITH BILLING - BILL HISTORY
# ===============================

def view_bill_history():
    print("\n===== CUSTOMER BILL HISTORY =====\n")

    conn = sqlite3.connect("goldsmith.db")
    cursor = conn.cursor()

    customer_name = input("Enter customer name: ").strip()

    if not customer_name:
        print("❌ Customer name required")
        conn.close()
        return

    # -------------------------------
    # Check customer exists
    # -------------------------------
    cursor.execute(
        "SELECT customer_id FROM customers WHERE customer_name = ?",
        (customer_name,)
    )
    customer = cursor.fetchone()

    if not customer:
        print("❌ Customer not found")
        conn.close()
        return

    customer_id = customer[0]

    # -------------------------------
    # Fetch bills
    # -------------------------------
    cursor.execute("""
        SELECT
            bill_id,
            bill_date,
            total_cash_amount,
            total_gold_weight,
            cash_paid,
            gold_paid,
            cash_due,
            gold_due
        FROM bills
        WHERE customer_name = ?
        ORDER BY bill_date ASC
    """, (customer_name,))

    bills = cursor.fetchall()

    if not bills:
        print("ℹ️ No bills found for this customer")
        conn.close()
        return

    # -------------------------------
    # Display
    # -------------------------------
    print(f"\nCustomer: {customer_name}")
    print("-" * 80)

    for bill in bills:
        (
            bill_id,
            bill_date,
            total_cash,
            total_gold,
            paid_cash,
            paid_gold,
            cash_due,
            gold_due
        ) = bill

        print(f"Bill ID     : {bill_id}")
        print(f"Date        : {bill_date}")
        print(f"Total Amt   : ₹{round(total_cash, 2)}")
        print(f"Fine Gold   : {round(total_gold, 4)} g")
        print(f"Cash Paid  : ₹{round(paid_cash, 2)}")
        print(f"Gold Paid  : {round(paid_gold, 4)} g")
        print(f"Cash Due + : ₹{round(cash_due, 2)}")
        print(f"Gold Due + : {round(gold_due, 4)} g")
        print("-" * 80)

    conn.close()
    print("\n✅ End of bill history\n")


# -------------------------------
# Program start
# -------------------------------
if __name__ == "__main__":
    view_bill_history()
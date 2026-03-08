import sqlite3

# ===============================
# GOLD SMITH BILLING - CREATE BILL
# ===============================

def create_bill():
    print("\n===== CREATE NEW BILL =====\n")

    # -------------------------------
    # Database connection
    # -------------------------------
    conn = sqlite3.connect("goldsmith.db")
    cursor = conn.cursor()

    # -------------------------------
    # Default OLD DUE (IMPORTANT)
    # -------------------------------
    old_cash_due = 0
    old_gold_due = 0

    # -------------------------------
    # Customer
    # -------------------------------
    customer_name = input("Customer name: ").strip()
    
    if not customer_name:
        print("❌ Customer name required")
        conn.close()
        return

    # -------------------------------
    # Fetch or create customer
    # -------------------------------
    cursor.execute(
        "SELECT cash_due, gold_due FROM customers WHERE customer_name = ?",
        (customer_name,)
    )
    row = cursor.fetchone()

    if row:
        old_cash_due = row[0]
        old_gold_due = row[1]
    else:
        cursor.execute(
            "INSERT INTO customers (customer_name, cash_due, gold_due) VALUES (?, 0, 0)",
            (customer_name,)
        )
        conn.commit()
        print("🆕 New customer added:", customer_name)

    # -------------------------------
    # Items input
    # -------------------------------
    items = []
    last_rate = 0

    while True:
        # When you save the data...
        name = input("Item name (or done): ").strip()
        if name.lower() == "done":
            break

        weight = float(input("Gross weight (g): "))
        purity = float(input("Purity (%): "))
        rate = float(input("Rate per gram: "))
        last_rate = rate

        fine_gold = weight * (purity / 100)

        items.append({
            "name": name,
            "weight": weight,
            "purity": purity,
            "fine_gold": fine_gold
        })

    if not items:
        print("❌ No items added. Bill cancelled.")
        conn.close()
        return

    # -------------------------------
    # Total calculation
    # -------------------------------
    total_fine_gold = 0
    for item in items:
        total_fine_gold += item["weight"] * (item["purity"] / 100)

    # -------------------------------
    # MAKING & LESS (IN GRAMS)
    # -------------------------------
    making_charges = float(input("Making Charges (g): "))
    less = float(input("Less (g): "))

    total_fine_gold = round(total_fine_gold + making_charges - less, 4)

    # Convert to money
    total_amount = round(total_fine_gold * last_rate, 2)

    # -------------------------------
    # Payments
    # -------------------------------
    cash_paid = float(input("Cash paid: "))
    # gold_paid = float(input("Gold paid (g): "))

    gold_paid_type = input("Gold paid type (pure/impure): ").strip().lower()
    gold_paid = float(input("Gold paid weight (g): "))

    gold_paid_fine = 0

    if gold_paid_type == "pure":
        gold_paid_fine = gold_paid
        gold_paid_purity = 100
    else:
        gold_paid_purity = float(input("Gold purity (%): "))
        gold_paid_fine = gold_paid * (gold_paid_purity / 100)

    gold_paid_fine = round(gold_paid_fine, 4)

    # -------------------------------
    # CURRENT BILL DUE
    # -------------------------------
    # cash_paid_in_gold = cash_paid / last_rate
    # total_gold_paid = gold_paid + cash_paid_in_gold
    cash_paid_in_gold = cash_paid / last_rate
    total_gold_paid = gold_paid_fine + cash_paid_in_gold

    gold_due = round(total_fine_gold - total_gold_paid, 4)
    cash_due = 0.0

    # -------------------------------
    # TOTAL DUE (OLD + CURRENT)
    # -------------------------------
    total_cash_due = round(old_cash_due + cash_due, 2)
    total_gold_due = round(old_gold_due + gold_due, 4)

    # Labour charges
    labour_charges = float(input("Labour Charges (₹): "))

    # -------------------------------
    # SAVE BILL
    # -------------------------------
    cursor.execute("""
        INSERT INTO bills (
            bill_date,
            customer_name,
            total_cash_amount,
            total_gold_weight,
            old_cash_balance,
            old_gold_balance,
            cash_due,
            gold_due,
            fine_gold,
            gold_rate,
            cash_paid,
            gold_paid,
            total_amount,
            making_charges,
            less,
            labour_charges
        ) VALUES (
            datetime('now'),
            ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?
        )
    """, (
        customer_name,
        total_amount,
        total_fine_gold,
        old_cash_due,
        old_gold_due,
        total_cash_due,
        total_gold_due,
        total_fine_gold,
        last_rate,
        cash_paid,
        gold_paid,
        total_amount,
        making_charges,
        less,
        labour_charges
    ))

    # -------------------------------
    # UPDATE CUSTOMER TOTAL DUE
    # -------------------------------
    cursor.execute("""
        UPDATE customers
        SET cash_due = ?, gold_due = ?
        WHERE customer_name = ?
    """, (
        total_cash_due,
        total_gold_due,
        customer_name
    ))

    conn.commit()
    conn.close()

    # -------------------------------
    # Final Output
    # -------------------------------
    print("\n" + "=" * 45)
    print("        🟡 SIRVI CHAINS 🟡")
    print("=" * 45)

    print(f"Customer Name    : {customer_name}")
    print("-" * 45)

    print("ITEM DETAILS")
    print("-" * 45)
    print(f"{'Item':<12}{'Gross(g)':<12}{'Purity(%)':<12}{'Fine(g)':<10}")
    print("-" * 45)

    for item in items:
        print(
             f"{item['name']:<12}"
             f"{item['weight']:<12.3f}"
             f"{item['purity']:<12.1f}"
            f"{item['fine_gold']:<10.4f}"
    )

    print("-" * 45)
    print(f"Total Fine Gold  : {total_fine_gold:.3f} g")
    print(f"Gold Rate        : ₹{last_rate:.2f} / g")
    # print(f"Gold Value       : ₹{total_amount:.2f}")

    if abs(making_charges) > 0:
        print(f"Making Charges   : {making_charges:.3f} g")

    if abs(less) > 0:
        print(f"Less             : {less:.3f} g")

    print("-" * 45)

    print("PAYMENT DETAILS")
    print(f"Cash Paid        : ₹{cash_paid:.2f} x {last_rate:.2f}= {cash_paid_in_gold:.3f}g")

    if gold_paid_type == "pure":
        print(f"Gold Paid        : {gold_paid:.3f} g (PURE)")
    else:
        print(f"Gold Paid        : {gold_paid:.3f} g x {gold_paid_purity:.2f}%")
        print(f"Gold Paid (Fine) : {gold_paid_fine:.3f} g")
    print("-" * 45)

    print("PREVIOUS BALANCE")
    print(f"Old Gold Due     : {old_gold_due:.3f} g")
    print(f"Old Cash Due     : ₹{old_cash_due:.2f}")

    print("-" * 45)
    print("TOTAL DUE SUMMARY")
    print(f"Total Gold Due   : {total_gold_due:.3f} g")
    print(f"Total Cash Due   : ₹{total_cash_due:.2f}")

    if labour_charges > 0:
        print("-" * 45)
    print(f"Labour Charges   : ₹{labour_charges:.2f}")

    print("=" * 45)
    print("        🙏 THANK YOU – VISIT AGAIN 🙏")
    print("=" * 45 + "\n")


# -------------------------------
# Program start
# -------------------------------
if __name__ == "__main__":
    create_bill()
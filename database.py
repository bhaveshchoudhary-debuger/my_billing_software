import sqlite3

# Connect to SQLite database (creates file if not exists)
conn = sqlite3.connect("goldsmith.db")
cursor = conn.cursor()

# -----------------------------
# Customers table
# -----------------------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS customers (
    customer_id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_name TEXT UNIQUE NOT NULL COLLATE NOCASE,
    cash_due REAL DEFAULT 0,
    gold_due REAL DEFAULT 0
)
""")
# -----------------------------
# Bills table
# -----------------------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS bills (
    bill_id INTEGER PRIMARY KEY AUTOINCREMENT,
    bill_date TEXT NOT NULL,
    customer_id INTEGER,
    total_cash_amount REAL,
    total_gold_weight REAL,
    paid_cash REAL,
    paid_gold REAL,
    cash_due_added REAL,
    gold_due_added REAL,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
)
""")

# -----------------------------
# Bill items table
# -----------------------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS bill_items (
    item_id INTEGER PRIMARY KEY AUTOINCREMENT,
    bill_id INTEGER,
    item_name TEXT,
    weight REAL,
    purity REAL,
    rate REAL,
    fine_gold REAL,
    price REAL,
    FOREIGN KEY (bill_id) REFERENCES bills(bill_id)
)
""")

# -----------------------------
# Inventory log table
# -----------------------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS inventory_log (
    log_id INTEGER PRIMARY KEY AUTOINCREMENT,
    log_date TEXT,
    gold_in REAL,
    gold_out REAL,
    balance REAL
)
""")

# Save changes and close connection
conn.commit()
conn.close()

print("✅ Database created successfully: goldsmith.db")
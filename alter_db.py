# import sqlite3
# # import os

# db_path = os.path.join(os.path.dirname(__file__), "goldsmith.db")
# conn = sqlite3.connect(db_path)
# cursor = conn.cursor()

# # try:
# #     cursor.execute("ALTER TABLE bill_items ADD COLUMN purity REAL;")
# # except:
# #     print("ℹ️ purity column already exists")

# # try:
# #     cursor.execute("ALTER TABLE bill_items ADD COLUMN fine_gold REAL;")
# # except:
# #     print("ℹ️ fine_gold column already exists")
# cursor.execute("PRAGMA table_info(bills)")
# print(cursor.fetchall())

# conn.commit()
# conn.close()

# # print("✅ bill_items table updated successfully")
import sqlite3
import os

db_path = os.path.join(os.path.dirname(__file__), "goldsmith.db")
print("Using DB:", db_path)

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

cursor.execute("PRAGMA table_info(bills)")
print(cursor.fetchall())
cursor.execute("PRAGMA table_info(bills)")
for col in cursor.fetchall():
    print(col[1])

conn.commit()
conn.close()


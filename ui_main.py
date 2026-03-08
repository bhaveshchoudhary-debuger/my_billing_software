from flask  import Flask, render_template
import sqlite3

app = Flask(__name__)

def get_bills():
    conn = sqlite3.connect("goldsmith.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM bills")
    data = cursor.fetchall()

    conn.close()
    return data


@app.route("/")
def bills():
    bills = get_bills()
    return render_template("bill.html", bills=bills)


if __name__ == "__main__":
    app.run(debug=True)
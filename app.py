import sqlite3
from flask import Flask, redirect, render_template, request

app = Flask(__name__)
DB = "inventory.db"

def init_db():
    with sqlite3.connect(DB) as con:
        con.execute('''
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                quantity INTEGER NOT NULL,
                price REAL NOT NULL
            )
        ''')

@app.route("/")
def index():
    init_db()
    with sqlite3.connect(DB) as con:
        products = con.execute("SELECT * FROM products").fetchall()
    return render_template("index.html", products=products)

@app.route("/add", methods=["POST"])
def add_product():
    with sqlite3.connect(DB) as con:
        con.execute(
            "INSERT INTO products(name, quantity, price) VALUES (?, ?, ?)",
            (request.form["name"], int(request.form["quantity"]), float(request.form["price"]))
        )
    return redirect("/")

if __name__ == "__main__":
    init_db()
    app.run(debug=True)

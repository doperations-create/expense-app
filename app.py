from flask import Flask, request, jsonify, render_template
import sqlite3
from datetime import datetime

app = Flask(__name__)

# ---------- DATABASE SETUP ----------
def init_db():
    conn = sqlite3.connect('expenses.db')
    c = conn.cursor()

    c.execute('''
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            amount REAL,
            category TEXT,
            notes TEXT,
            date TEXT
        )
    ''')

    conn.commit()
    conn.close()

init_db()

# ---------- ROUTES ----------

@app.route('/')
def home():
    return render_template('index.html')

# ADD EXPENSE
@app.route('/add_expense', methods=['POST'])
def add_expense():
    data = request.json

    conn = sqlite3.connect('expenses.db')
    c = conn.cursor()

    c.execute("INSERT INTO expenses (name, amount, category, notes, date) VALUES (?, ?, ?, ?, ?)",
              (data['name'], data['amount'], data['category'], data['notes'], datetime.now().strftime("%Y-%m-%d")))

    conn.commit()
    conn.close()

    return jsonify({"message": "Added"})

# GET ALL
@app.route('/get_expenses')
def get_expenses():
    conn = sqlite3.connect('expenses.db')
    c = conn.cursor()

    c.execute("SELECT * FROM expenses ORDER BY id DESC")
    data = c.fetchall()

    conn.close()

    return jsonify(data)

# DELETE
@app.route('/delete/<int:id>', methods=['DELETE'])
def delete(id):
    conn = sqlite3.connect('expenses.db')
    c = conn.cursor()

    c.execute("DELETE FROM expenses WHERE id=?", (id,))
    conn.commit()
    conn.close()

    return jsonify({"message": "Deleted"})

# MONTHLY TOTAL
@app.route('/monthly_total')
def monthly_total():
    conn = sqlite3.connect('expenses.db')
    c = conn.cursor()

    month = datetime.now().strftime("%Y-%m")

    c.execute("SELECT SUM(amount) FROM expenses WHERE date LIKE ?", (f"{month}%",))
    total = c.fetchone()[0]

    conn.close()

    return jsonify({"total": total if total else 0})

# USERS + CATEGORY
@app.route('/meta')
def meta():
    return jsonify({
        "users": ["Sanoop", "Amma", "Brother"],
        "categories": ["Food", "Travel", "Rent", "Shopping", "Other"]
    })

# RUN
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0')
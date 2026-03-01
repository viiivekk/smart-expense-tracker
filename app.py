import streamlit as st
import sqlite3
from datetime import date

# Connect to database
conn = sqlite3.connect("expenses.db", check_same_thread=False)
cursor = conn.cursor()

# Create table if not exists
cursor.execute("""
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    amount REAL,
    category TEXT,
    date TEXT
)
""")
conn.commit()

st.title("💰 Smart Expense Tracker")

# Add Expense
st.header("Add Expense")

title = st.text_input("Title")
amount = st.number_input("Amount", min_value=0.0)
category = st.text_input("Category")

if st.button("Add Expense"):
    cursor.execute(
        "INSERT INTO expenses (title, amount, category, date) VALUES (?, ?, ?, ?)",
        (title, amount, category, str(date.today()))
    )
    conn.commit()
    st.success("Expense Added Successfully!")

# Show Expenses
st.header("All Expenses")

if st.button("Show Expenses"):
    cursor.execute("SELECT * FROM expenses")
    rows = cursor.fetchall()
    st.write(rows)

# Summary
st.header("Total Spending")

if st.button("Calculate Total"):
    cursor.execute("SELECT SUM(amount) FROM expenses")
    total = cursor.fetchone()[0]
    st.write(f"Total Spent: ₹{total if total else 0}")
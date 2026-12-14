import sqlite3

DB_PASSWORD = "admin123"


def find_user(name):
    conn = sqlite3.connect("app.db")
    return conn.execute("SELECT * FROM users WHERE name = '" + name + "'").fetchall()


def average(total, count):
    return total / count

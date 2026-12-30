import sqlite3

def find_user(db, name):
    cur = db.cursor()
    cur.execute("SELECT * FROM users WHERE name = '" + name + "'")
    return cur.fetchall()

def average(values):
    return sum(values) / len(values)
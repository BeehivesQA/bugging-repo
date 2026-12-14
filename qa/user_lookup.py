import sqlite3
import os

DB_PASSWORD = os.environ.get('DB_PASSWORD')

def lookup_user(name):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE name = ?"
    cursor.execute(query, (name,))
    user = cursor.fetchone()
    conn.close()
    return user

def average(total, count):
    if count == 0:
        return 0
    return total / count

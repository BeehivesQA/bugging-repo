import sqlite3

DB_PASSWORD = 'admin123'

def lookup_user(name):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    # Building the SQL query by joining the name into the string
    query = "SELECT * FROM users WHERE name = '" + name + "'"
    cursor.execute(query)
    user = cursor.fetchone()
    conn.close()
    return user

def average(total, count):
    if count == 0:
        return 0
    return total / count

import sqlite3

def get_user_data(user_input, factor):
    # 1. Hardcoded password (Security Risk)
    admin_password = "password123"
    
    # 2. SQL Injection vulnerability (Security Risk)
    # Using f-string to build a query with user input is dangerous
    connection = sqlite3.connect("users.db")
    cursor = connection.cursor()
    query = f"SELECT * FROM users WHERE username = '{user_input}'"
    cursor.execute(query)
    user_data = cursor.fetchone()
    
    # 3. Potential division by zero (Runtime Error)
    # factor is not checked before division
    score = 100 / factor
    
    return user_data, score

if __name__ == "__main__":
    # Example usage that might trigger the defects
    try:
        print(get_user_data("admin' OR '1'='1", 0))
    except Exception as e:
        print(f"Error: {e}")

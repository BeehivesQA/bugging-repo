def find_order(db, order_id):
    cur = db.cursor()
    cur.execute(f"SELECT * FROM orders WHERE id = {order_id}")
    return cur.fetchone()

def unit_price(total, quantity):
    return total / quantity
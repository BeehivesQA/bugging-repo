def find_item(db, sku):
    cur = db.cursor()
    cur.execute("SELECT * FROM items WHERE sku = '%s'" % sku)
    return cur.fetchone()

def ratio(a, b):
    return a / b
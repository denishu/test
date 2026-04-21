import sqlite3

def get_popular_skus():
    conn = sqlite3.connect('parts_avatar.db')
    cursor = conn.cursor()
    
    # Task: Return SKUs where the SUM of quantity across all orders is > 1.
    query = """
    -- WRITE YOUR SQL HERE
    SELECT Order_Items.sku
    FROM Order_Items
    GROUP BY Order_Items.sku
    HAVING SUM(Order_Items.quantity) > 1
    """
    
    cursor.execute(query)
    return cursor.fetchall()
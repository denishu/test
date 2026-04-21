import sqlite3

def get_customer_spend():
    conn = sqlite3.connect('parts_avatar.db')
    cursor = conn.cursor()
    
    # Task: Join Customers, Orders, and Order_Items to calculate 
    # total spend (price * quantity) per Customer Name.
    query = """
    -- SELECT Customers.name, Order_Items.price * Order_Items.quantity AS total_spend
    FROM Customers
    JOIN Orders
    JOIN Order_Items
    ON Customers.customer_id = Orders.customer_id 
    AND Orders.order_id = Order_Items.order_id
    GROUP BY Customers.name
    """
    
    cursor.execute(query)
    results = cursor.fetchall()
    conn.close()
    return results
import sqlite3

con = sqlite3.connect("data/processed/olist.db")

checks = {
    "order status counts":
        "SELECT order_status, COUNT(*) FROM raw_orders GROUP BY 1 ORDER BY 2 DESC",
    "purchase date range":
        "SELECT MIN(order_purchase_timestamp), MAX(order_purchase_timestamp) FROM raw_orders",
    "unique customers (customer_unique_id)":
        "SELECT COUNT(DISTINCT customer_unique_id) FROM raw_customers",
    "orders with no items":
        "SELECT COUNT(*) FROM raw_orders WHERE order_id NOT IN (SELECT order_id FROM raw_order_items)",
    "items with no matching order":
        "SELECT COUNT(*) FROM raw_order_items WHERE order_id NOT IN (SELECT order_id FROM raw_orders)",
    "delivered orders with no delivery date":
        "SELECT COUNT(*) FROM raw_orders WHERE order_status='delivered' AND order_delivered_customer_date IS NULL",
    "orders with more than one review":
        "SELECT COUNT(*) FROM (SELECT order_id FROM raw_order_reviews GROUP BY 1 HAVING COUNT(*)>1)",
    "products with no matching category translation":
        "SELECT COUNT(*) FROM raw_products WHERE product_category_name IS NOT NULL AND product_category_name NOT IN (SELECT product_category_name FROM raw_product_category_name_translation)",
}

for name, sql in checks.items():
    print("-", name)
    for row in con.execute(sql).fetchall():
        print("   ", row)
con.close()
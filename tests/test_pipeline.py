import sqlite3
import pytest


@pytest.fixture(scope="module")
def con():
    c = sqlite3.connect("data/processed/olist.db")
    yield c
    c.close()


def one(con, sql):
    return con.execute(sql).fetchone()[0]


def test_clean_orders_keeps_all_orders(con):
    assert one(con, "SELECT COUNT(*) FROM clean_orders") == one(con, "SELECT COUNT(*) FROM raw_orders")


def test_one_review_per_order(con):
    assert one(con, "SELECT COUNT(*) FROM clean_reviews") == one(con, "SELECT COUNT(DISTINCT order_id) FROM clean_reviews")


def test_fact_sales_has_no_duplicate_items(con):
    total = one(con, "SELECT COUNT(*) FROM fact_sales")
    keys = one(con, "SELECT COUNT(*) FROM (SELECT DISTINCT order_id, item_no FROM fact_sales)")
    assert total == keys


def test_fact_sales_revenue_matches_source(con):
    fact = one(con, "SELECT ROUND(SUM(price), 2) FROM fact_sales")
    src = one(con, """SELECT ROUND(SUM(i.price), 2)
                      FROM raw_order_items i JOIN raw_orders o ON o.order_id = i.order_id
                      WHERE o.order_status = 'delivered'
                        AND o.order_delivered_customer_date IS NOT NULL""")
    assert fact == src


def test_dim_customer_is_unique(con):
    assert one(con, "SELECT COUNT(*) FROM dim_customer") == one(con, "SELECT COUNT(DISTINCT customer_unique_id) FROM dim_customer")


def test_every_fact_row_has_a_customer(con):
    assert one(con, "SELECT COUNT(*) FROM fact_sales WHERE customer_unique_id NOT IN (SELECT customer_unique_id FROM dim_customer)") == 0


def test_every_fact_row_has_a_product(con):
    assert one(con, "SELECT COUNT(*) FROM fact_sales WHERE product_id NOT IN (SELECT product_id FROM dim_product)") == 0


def test_every_fact_row_has_a_seller(con):
    assert one(con, "SELECT COUNT(*) FROM fact_sales WHERE seller_id NOT IN (SELECT seller_id FROM dim_seller)") == 0


def test_every_customer_has_one_segment(con):
    assert one(con, "SELECT COUNT(*) FROM customer_segments") == one(con, "SELECT COUNT(DISTINCT customer_unique_id) FROM fact_sales")


def test_segment_revenue_matches_fact(con):
    seg = one(con, "SELECT ROUND(SUM(monetary), 2) FROM customer_segments")
    fact = one(con, "SELECT ROUND(SUM(price), 2) FROM fact_sales")
    assert seg == fact
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from database import create_tables, create_connection
from pipeline import insert_customers, insert_transactions

def test_insert_customers():
    create_tables()
    insert_customers()
    conn = create_connection()
    count = conn.execute("SELECT COUNT(*) FROM customers").fetchone()[0]
    conn.close()
    assert count >= 6, "At least 6 customers should be inserted"

def test_insert_transactions():
    insert_transactions()
    conn = create_connection()
    count = conn.execute("SELECT COUNT(*) FROM transactions").fetchone()[0]
    conn.close()
    assert count >= 9
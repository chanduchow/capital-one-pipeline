import os
import sqlite3
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from database import create_tables, create_connection

def test_database_creation():
    create_tables()
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
    tables = [row[0] for row in cursor.fetchall()]
    conn.close()
    assert "customers" in tables
    assert "transactions" in tables
    assert "fraud_alerts" in tables

def test_connection_works():
    conn = create_connection()
    assert conn is not None
    conn.close()
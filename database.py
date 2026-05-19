import sqlite3

DB_NAME = "capital_one.db"

def create_connection():
    return sqlite3.connect(DB_NAME)

def create_tables():
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS customers (
            customer_id   INTEGER PRIMARY KEY AUTOINCREMENT,
            name          TEXT NOT NULL,
            email         TEXT UNIQUE,
            city          TEXT,
            state         TEXT,
            credit_score  INTEGER,
            card_type     TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            txn_id        INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_id   INTEGER,
            txn_date      TEXT,
            amount        REAL,
            merchant      TEXT,
            category      TEXT,
            status        TEXT,
            FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS fraud_alerts (
            alert_id      INTEGER PRIMARY KEY AUTOINCREMENT,
            txn_id        INTEGER,
            alert_reason  TEXT,
            resolved      TEXT DEFAULT 'No'
        )
    """)
    conn.commit()
    conn.close()
    print("✅ Tables created!")
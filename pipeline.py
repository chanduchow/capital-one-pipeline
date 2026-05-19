from database import create_connection

def insert_customers():
    customers = [
        ("Chandu Kumar", "chandu@email.com", "Richmond", "VA", 780, "Venture X"),
        ("Priya Sharma", "priya@email.com", "McLean", "VA", 720, "Quicksilver"),
        ("Arjun Reddy", "arjun@email.com", "Charlotte", "NC", 650, "Platinum"),
        ("Sunita Rao", "sunita@email.com", "Dallas", "TX", 810, "Venture X"),
        ("Ravi Nair", "ravi@email.com", "New York", "NY", 590, "Secured"),
        ("Divya Menon", "divya@email.com", "Austin", "TX", 760, "Savor"),
    ]
    conn = create_connection()
    conn.executemany("""
        INSERT OR IGNORE INTO customers
        (name, email, city, state, credit_score, card_type)
        VALUES (?, ?, ?, ?, ?, ?)
    """, customers)
    conn.commit()
    conn.close()
    print(f"✅ {len(customers)} customers inserted!")

def insert_transactions():
    transactions = [
        (1, "2024-01-05", 120.50, "Amazon", "Shopping", "Approved"),
        (1, "2024-01-12", 4500.00, "Delta Airlines", "Travel", "Approved"),
        (2, "2024-01-15", 45.00, "Starbucks", "Food", "Approved"),
        (2, "2024-01-20", 9999.00, "Unknown Vendor", "Shopping", "Flagged"),
        (3, "2024-02-01", 300.00, "Walmart", "Groceries", "Approved"),
        (4, "2024-02-10", 1200.00, "Apple Store", "Shopping", "Approved"),
        (5, "2024-02-14", 80.00, "Netflix", "Bills", "Approved"),
        (6, "2024-03-05", 7500.00, "Vegas Hotel", "Travel", "Approved"),
        (3, "2024-04-15", 8800.00, "Unknown ATM", "Cash", "Flagged"),
    ]
    conn = create_connection()
    conn.executemany("""
        INSERT INTO transactions
        (customer_id, txn_date, amount, merchant, category, status)
        VALUES (?, ?, ?, ?, ?, ?)
    """, transactions)
    conn.commit()
    conn.close()
    print(f"✅ {len(transactions)} transactions inserted!")

def insert_fraud_alerts():
    alerts = [
        (4, "High amount unknown vendor", "No"),
        (9, "Suspicious ATM withdrawal", "No"),
    ]
    conn = create_connection()
    conn.executemany("""
        INSERT INTO fraud_alerts (txn_id, alert_reason, resolved)
        VALUES (?, ?, ?)
    """, alerts)
    conn.commit()
    conn.close()
    print(f"✅ {len(alerts)} fraud alerts inserted!")
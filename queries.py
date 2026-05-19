from tabulate import tabulate
from database import create_connection

def run_query(title, sql):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute(sql)
    rows = cursor.fetchall()
    headers = [d[0] for d in cursor.description]
    conn.close()
    print(f"\n{'='*60}\n📊 {title}\n{'='*60}")
    print(tabulate(rows, headers=headers, tablefmt="grid"))

def run_all():
    run_query("Customers", "SELECT * FROM customers ORDER BY credit_score DESC")

    run_query("Spending by Category", """
        SELECT category,
               COUNT(*) AS txns,
               ROUND(SUM(amount), 2) AS total,
               ROUND(AVG(amount), 2) AS average
        FROM transactions
        GROUP BY category
        ORDER BY total DESC
    """)

    run_query("Top Customers by Spend", """
        SELECT c.name, c.card_type,
               COUNT(t.txn_id) AS txns,
               ROUND(SUM(t.amount), 2) AS total_spent
        FROM customers c
        JOIN transactions t ON c.customer_id = t.customer_id
        GROUP BY c.customer_id
        ORDER BY total_spent DESC
    """)

    run_query("🚨 Fraud Alerts", """
        SELECT c.name, t.merchant, t.amount,
               fa.alert_reason, fa.resolved
        FROM fraud_alerts fa
        JOIN transactions t ON fa.txn_id = t.txn_id
        JOIN customers c ON t.customer_id = c.customer_id
    """)
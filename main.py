from database import create_tables
from pipeline import insert_customers, insert_transactions, insert_fraud_alerts
from queries import run_all

def main():
    print("🏦 Capital One Data Pipeline v1.0\n")
    create_tables()
    insert_customers()
    insert_transactions()
    insert_fraud_alerts()
    run_all()
    print("\n✅ Done!")

if __name__ == "__main__":
    main()
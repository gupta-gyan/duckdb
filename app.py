import duckdb
import re
from pathlib import Path

DB_PATH = Path("poc.duckdb")

def generate_sql(question: str):
    q = question.lower()

    if "total" in q and ("sales" in q or "amount" in q):
        return "SELECT SUM(amount) AS total_amount FROM orders", []

    if "orders by status" in q:
        return """
        SELECT status, COUNT(*) AS cnt, SUM(amount) AS total_amount
        FROM orders
        GROUP BY status
        ORDER BY cnt DESC
        """, []

    m = re.search(r"orders for (\w+)", q)
    if m:
        return """
        SELECT o.order_id, o.order_date, o.amount, o.status
        FROM orders o
        JOIN customers c ON c.customer_id = o.customer_id
        WHERE lower(c.name) = ?
        ORDER BY o.order_date DESC
        """, [m.group(1)]

    return "SELECT * FROM orders ORDER BY order_date DESC LIMIT 10", []

def main():
    if not DB_PATH.exists():
        raise SystemExit("Run seed_duckdb.py first")

    con = duckdb.connect(str(DB_PATH))
    print("DuckDB POC (type 'exit' to quit)")

    while True:
        q = input("> ").strip()
        if q.lower() in ("exit", "quit"):
            break

        sql, params = generate_sql(q)
        df = con.execute(sql, params).df()
        print(df.to_string(index=False))

    con.close()

if __name__ == "__main__":
    main()

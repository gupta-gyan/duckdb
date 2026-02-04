import duckdb
from pathlib import Path

DB_PATH = Path("poc.duckdb")

def main():
    con = duckdb.connect(str(DB_PATH))

    con.execute("""
    CREATE TABLE IF NOT EXISTS customers (
        customer_id INTEGER,
        name TEXT,
        city TEXT
    );
    """)

    con.execute("""
    CREATE TABLE IF NOT EXISTS orders (
        order_id INTEGER,
        customer_id INTEGER,
        order_date DATE,
        amount DOUBLE,
        status TEXT
    );
    """)

    con.execute("DELETE FROM customers;")
    con.execute("DELETE FROM orders;")

    con.executemany(
        "INSERT INTO customers VALUES (?, ?, ?)",
        [
            (1, "Aparna", "Delhi"),
            (2, "Rahul", "Mumbai"),
            (3, "Neha", "Bengaluru"),
            (4, "Sanjay", "Delhi"),
        ],
    )

    con.executemany(
        "INSERT INTO orders VALUES (?, ?, ?, ?, ?)",
        [
            (101, 1, "2026-01-02", 1200.0, "DELIVERED"),
            (102, 1, "2026-01-15", 800.0, "CANCELLED"),
            (103, 2, "2026-01-10", 2300.0, "DELIVERED"),
            (104, 3, "2026-01-21", 450.0, "DELIVERED"),
            (105, 4, "2026-02-01", 1500.0, "PROCESSING"),
            (106, 2, "2026-02-02", 500.0, "DELIVERED"),
            (107, 3, "2026-02-02", 1750.0, "DELIVERED"),
            (108, 1, "2026-02-03", 950.0, "DELIVERED"),
        ],
    )

    cust_count = con.execute("SELECT COUNT(*) FROM customers").fetchone()[0]
    order_count = con.execute("SELECT COUNT(*) FROM orders").fetchone()[0]

    print(f"Seeded DuckDB at {DB_PATH} | customers={cust_count} | orders={order_count}")
    con.close()

if __name__ == "__main__":
    main()

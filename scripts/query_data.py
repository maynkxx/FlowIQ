import pandas as pd
import sqlite3
import os

PARQUET_FILE = "data/sales.parquet"
DB_FILE = "data/sales.db"


def run_queries():
    if not os.path.exists(PARQUET_FILE):
        print("Parquet file not found. Run load.py first.")
        return

    df = pd.read_parquet(PARQUET_FILE)
    print(f"Loaded {len(df)} rows from Parquet")

    conn = sqlite3.connect(DB_FILE)

    df.to_sql("sales", conn, if_exists="replace", index=False)
    print("Data loaded into SQLite database")

    cursor = conn.cursor()

    print("\n--- Analytics Results ---")

    cursor.execute("SELECT SUM(total_amount) FROM sales")
    print("Total Revenue:", cursor.fetchone()[0])

    cursor.execute("""
        SELECT product, SUM(quantity) AS total_sold
        FROM sales
        GROUP BY product
        ORDER BY total_sold DESC
        LIMIT 1
    """)
    print("Top Product:", cursor.fetchone())

    cursor.execute("""
        SELECT country, SUM(total_amount) AS revenue
        FROM sales
        GROUP BY country
        ORDER BY revenue DESC
    """)

    print("\nRevenue by Country:")
    for row in cursor.fetchall():
        print(row)

    conn.close()
    print("\nQuery execution completed.")


if __name__ == "__main__":
    run_queries()

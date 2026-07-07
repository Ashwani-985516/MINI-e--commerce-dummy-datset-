import csv
import sqlite3
from pathlib import Path

WORKDIR = Path("d:/Mini- e commerce")
CSV_PATH = WORKDIR / "cleaned_sales_dataset_2024.csv"
DB_PATH = WORKDIR / "sales_data.db"

CREATE_SQL = """
CREATE TABLE IF NOT EXISTS sales (
    Order_ID INTEGER PRIMARY KEY,
    Order_Date TEXT,
    Month TEXT,
    Quarter TEXT,
    Year INTEGER,
    Region TEXT,
    State TEXT,
    City TEXT,
    Salesman_Name TEXT,
    Product_Category TEXT,
    Product_Name TEXT,
    Quantity INTEGER,
    Unit_Price REAL,
    Discount_Percent REAL,
    Total_Amount REAL,
    Cost_Price REAL,
    Total_Cost REAL,
    Profit REAL,
    Profit_Percent REAL,
    Customer_Type TEXT,
    Payment_Method TEXT
);
"""

INSERT_SQL = """
INSERT OR REPLACE INTO sales (
    Order_ID, Order_Date, Month, Quarter, Year, Region, State, City,
    Salesman_Name, Product_Category, Product_Name, Quantity, Unit_Price,
    Discount_Percent, Total_Amount, Cost_Price, Total_Cost, Profit,
    Profit_Percent, Customer_Type, Payment_Method
) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?);
"""


def load_csv_to_db():
    if not CSV_PATH.exists():
        raise FileNotFoundError(f"Cleaned CSV not found: {CSV_PATH}")

    conn = sqlite3.connect(DB_PATH)
    conn.execute(CREATE_SQL)
    conn.execute("PRAGMA foreign_keys = ON")

    with CSV_PATH.open("r", encoding="utf-8", newline="") as csvfile:
        reader = csv.reader(csvfile)
        header = next(reader)
        rows = [tuple(row) for row in reader]

    with conn:
        conn.executemany(INSERT_SQL, rows)
    count = conn.execute("SELECT COUNT(*) FROM sales").fetchone()[0]
    conn.close()
    print(f"Loaded {count} rows into SQLite database: {DB_PATH}")


if __name__ == "__main__":
    load_csv_to_db()

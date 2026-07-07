from pathlib import Path
import csv
from decimal import Decimal, ROUND_HALF_UP

SRC_PATH = Path("d:/Sales_Dataset_2024.csv")
CLEAN_PATH = Path("d:/Mini- e commerce/cleaned_sales_dataset_2024.csv")

EXPECTED_HEADER = [
    "Order_ID",
    "Order_Date",
    "Month",
    "Quarter",
    "Year",
    "Region",
    "State",
    "City",
    "Salesman_Name",
    "Product_Category",
    "Product_Name",
    "Quantity",
    "Unit_Price",
    "Discount_Percent",
    "Total_Amount",
    "Cost_Price",
    "Total_Cost",
    "Profit",
    "Profit_Percent",
    "Customer_Type",
    "Payment_Method",
]


def to_decimal(value: str) -> Decimal:
    return Decimal(value.strip()) if value and value.strip() else Decimal("0")


def normalize_row(row):
    if len(row) == len(EXPECTED_HEADER) - 1:
        last = row[-1].strip()
        if " " in last:
            left, right = last.split(" ", 1)
            row[-1] = left
            row.append(right)
    return row


from datetime import datetime


def compute_values(row):
    qty = Decimal(row[11])
    unit_price = to_decimal(row[12])
    discount = to_decimal(row[13])
    cost_price = to_decimal(row[15])

    expected_total = (qty * unit_price * (Decimal("1") - discount / Decimal("100"))).quantize(
        Decimal("0.01"), rounding=ROUND_HALF_UP
    )
    expected_cost = (qty * cost_price).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    expected_profit = (expected_total - expected_cost).quantize(
        Decimal("0.01"), rounding=ROUND_HALF_UP
    )
    expected_profit_pct = (
        (expected_profit / expected_total * Decimal("100"))
        .quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
        if expected_total != 0
        else Decimal("0.00")
    )

    return {
        "expected_total": expected_total,
        "expected_cost": expected_cost,
        "expected_profit": expected_profit,
        "expected_profit_pct": expected_profit_pct,
    }


def parse_date(order_date: str):
    return datetime.strptime(order_date.strip(), "%Y-%m-%d")


def normalize_date_fields(row):
    try:
        order_date = parse_date(row[1])
    except ValueError:
        return row, False

    actual_month = row[2].strip()
    actual_quarter = row[3].strip()
    actual_year = row[4].strip()

    expected_month = order_date.strftime("%B")
    quarter = f"Q{((order_date.month - 1) // 3) + 1}"
    expected_year = str(order_date.year)

    changed = False
    if actual_month != expected_month:
        row[2] = expected_month
        changed = True
    if actual_quarter != quarter:
        row[3] = quarter
        changed = True
    if actual_year != expected_year:
        row[4] = expected_year
        changed = True

    return row, changed


def main():
    if not SRC_PATH.exists():
        raise FileNotFoundError(f"Source CSV not found: {SRC_PATH}")

    with SRC_PATH.open("r", encoding="utf-8", newline="") as f:
        reader = csv.reader(f)
        header = next(reader)
        if header != EXPECTED_HEADER:
            raise ValueError(f"Unexpected header columns: {header}")

        cleaned_rows = []
        bad_rows = []
        inconsistent_rows = []
        row_count = 0

        for line_number, row in enumerate(reader, start=2):
            row_count += 1
            row = normalize_row(row)
            if len(row) != len(EXPECTED_HEADER):
                bad_rows.append((line_number, len(row), row))
                continue

            computed = compute_values(row)
            if (
                to_decimal(row[14]) != computed["expected_total"]
                or to_decimal(row[16]) != computed["expected_cost"]
                or to_decimal(row[17]) != computed["expected_profit"]
            ):
                inconsistent_rows.append(
                    {
                        "line": line_number,
                        "order_id": row[0],
                        "expected_total": computed["expected_total"],
                        "actual_total": to_decimal(row[14]),
                        "expected_cost": computed["expected_cost"],
                        "actual_cost": to_decimal(row[16]),
                        "expected_profit": computed["expected_profit"],
                        "actual_profit": to_decimal(row[17]),
                    }
                )

            row[2], row[3], row[4] = row[2].strip(), row[3].strip(), row[4].strip()
            row, date_changed = normalize_date_fields(row)
            if date_changed:
                inconsistent_rows.append(
                    {
                        "line": line_number,
                        "order_id": row[0],
                        "date_fix": True,
                        "new_month": row[2],
                        "new_quarter": row[3],
                        "new_year": row[4],
                    }
                )

            cleaned_rows.append(row)

    with CLEAN_PATH.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(EXPECTED_HEADER)
        writer.writerows(cleaned_rows)

    print(f"Source rows read: {row_count}")
    print(f"Rows written: {len(cleaned_rows)}")
    print(f"Bad rows fixed/skipped: {len(bad_rows)}")
    print(f"Inconsistent computed rows: {len(inconsistent_rows)}")
    print(f"Clean CSV created: {CLEAN_PATH}")

    if bad_rows:
        print("\nBad rows:")
        for line_number, length, row in bad_rows:
            print(line_number, length, row)

    if inconsistent_rows:
        print("\nInconsistent rows:")
        for row in inconsistent_rows[:10]:
            print(row)


if __name__ == "__main__":
    main()

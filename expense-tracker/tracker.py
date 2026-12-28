"""A small local expense tracker for Python and SQLite practice."""
import argparse
import sqlite3
from datetime import date
from decimal import Decimal, InvalidOperation

def connect(path):
    db = sqlite3.connect(path)
    db.execute("""CREATE TABLE IF NOT EXISTS expenses (
        id INTEGER PRIMARY KEY, spent_on TEXT NOT NULL,
        category TEXT NOT NULL, amount_paise INTEGER NOT NULL CHECK(amount_paise > 0)
    )""")
    return db

def to_paise(value):
    try:
        amount = Decimal(value)
        if not amount.is_finite() or amount <= 0 or amount > Decimal("1000000"):
            raise ValueError("Use a positive amount up to 1000000.")
        paise = amount * 100
        if paise != paise.to_integral_value():
            raise ValueError("Use at most two decimal places.")
        return int(paise)
    except InvalidOperation as exc:
        raise ValueError("Invalid amount.") from exc

def money(paise):
    return f"INR {Decimal(paise)/100:.2f}"

def add_expense(db, spent_on, category, amount):
    day = date.fromisoformat(spent_on).isoformat()
    category = category.strip()
    if not category or len(category) > 50:
        raise ValueError("Category must contain 1 to 50 characters.")
    paise = to_paise(amount)
    with db:
        db.execute("INSERT INTO expenses(spent_on,category,amount_paise) VALUES (?,?,?)",
                   (day, category, paise))

def summary(db):
    return db.execute("SELECT category, SUM(amount_paise) FROM expenses GROUP BY category ORDER BY category").fetchall()

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", default="expenses.db", help="Local SQLite file")
    sub = parser.add_subparsers(dest="command", required=True)
    add = sub.add_parser("add")
    add.add_argument("category")
    add.add_argument("amount")
    add.add_argument("--date", default=date.today().isoformat())
    sub.add_parser("list")
    sub.add_parser("summary")
    args = parser.parse_args()
    db = connect(args.db)
    try:
        if args.command == "add":
            add_expense(db, args.date, args.category, args.amount)
            print("Expense added.")
        elif args.command == "list":
            for day, category, amount in db.execute("SELECT spent_on, category, amount_paise FROM expenses ORDER BY spent_on,id"):
                print(day, category, money(amount), sep=" | ")
        else:
            rows = summary(db)
            for category, amount in rows:
                print(category, money(amount), sep=" | ")
            print("Total:", money(sum(amount for _, amount in rows)))
    except (ValueError, sqlite3.Error) as exc:
        parser.exit(2, f"Error: {exc}\n")
    finally:
        db.close()

if __name__ == "__main__":
    main()

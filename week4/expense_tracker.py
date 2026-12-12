"""Week 4 - Mini Project: Persistent CSV Expense Tracker."""

import calendar
import csv
from datetime import datetime
from pathlib import Path

CSV_FILE = Path(__file__).with_name("expenses.csv")
FIELDNAMES = ["date", "category", "amount"]


def load_expenses(csv_path: Path = CSV_FILE) -> list[dict]:
    """Load expenses from CSV file if it exists."""
    expenses: list[dict] = []
    if not csv_path.exists():
        return expenses
    with csv_path.open("r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            expenses.append(
                {
                    "date": row["date"],
                    "category": row["category"],
                    "amount": float(row["amount"]),
                }
            )
    return expenses


def save_expenses(expenses: list[dict], csv_path: Path = CSV_FILE) -> None:
    """Save all expenses to the CSV file."""
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        for exp in expenses:
            writer.writerow(
                {
                    "date": exp["date"],
                    "category": exp["category"],
                    "amount": f"{exp['amount']:.2f}",
                }
            )


def add_expense(expenses: list[dict], csv_path: Path = CSV_FILE) -> None:
    """Prompt user for a new expense and persist it to CSV."""
    while True:
        date_str = input("Enter date (YYYY-MM-DD): ").strip()
        try:
            datetime.strptime(date_str, "%Y-%m-%d")
            break
        except ValueError:
            print("Invalid date format. Please use YYYY-MM-DD (e.g., 2026-11-18).")

    category = input("Enter category (e.g., Food, Transport, Utilities): ").strip()
    if not category:
        category = "General"
    category = category.title()

    while True:
        raw_amount = input("Enter amount (INR): ").strip()
        try:
            amount = float(raw_amount)
            if amount <= 0:
                print("Amount must be greater than 0.")
                continue
            break
        except ValueError:
            print("Invalid amount. Please enter a numeric value.")

    expenses.append({"date": date_str, "category": category, "amount": amount})
    save_expenses(expenses, csv_path)
    print(f"Added and saved: {date_str} | {category} | INR {amount:,.2f}")


def view_all_expenses(expenses: list[dict]) -> None:
    """Print every recorded expense sorted by date."""
    if not expenses:
        print("No expenses recorded yet.")
        return
    sorted_exp = sorted(expenses, key=lambda x: x["date"])
    print("\n--- All Recorded Expenses ---")
    print(f"{'No.':<4} {'Date':<12} {'Category':<16} {'Amount (INR)':>14}")
    print("-" * 50)
    for idx, exp in enumerate(sorted_exp, start=1):
        print(
            f"{idx:<4} {exp['date']:<12} {exp['category']:<16} {exp['amount']:>14,.2f}"
        )


def category_totals(expenses: list[dict]) -> dict[str, float]:
    """Return total spent per category."""
    totals: dict[str, float] = {}
    for exp in expenses:
        cat = exp["category"]
        totals[cat] = totals.get(cat, 0.0) + exp["amount"]
    return totals


def view_category_totals(expenses: list[dict]) -> None:
    """Display spending breakdown per category."""
    if not expenses:
        print("No expenses recorded yet.")
        return
    totals = category_totals(expenses)
    print("\n--- Total Spent per Category ---")
    print(f"{'Category':<18} {'Total (INR)':>14}")
    print("-" * 34)
    for cat, amt in sorted(totals.items(), key=lambda kv: kv[1], reverse=True):
        print(f"{cat:<18} {amt:>14,.2f}")


def view_monthly_summary(expenses: list[dict]) -> None:
    """Print total spent, highest category, and average per day."""
    if not expenses:
        print("No expenses recorded yet.")
        return

    month_input = input("Enter month to summarize (YYYY-MM, or press Enter for latest): ").strip()
    if not month_input:
        month_input = max(exp["date"][:7] for exp in expenses)

    monthly = [exp for exp in expenses if exp["date"].startswith(month_input)]
    if not monthly:
        print(f"No expenses found for {month_input}.")
        return

    year, month = map(int, month_input.split("-"))
    days_in_month = calendar.monthrange(year, month)[1]
    active_days = len({exp["date"] for exp in monthly})

    total_spent = sum(exp["amount"] for exp in monthly)
    cat_totals = category_totals(monthly)
    highest_cat = max(cat_totals, key=cat_totals.get)
    avg_per_month_day = total_spent / days_in_month
    avg_per_active_day = total_spent / active_days

    print(f"\n=== Monthly Summary ({month_input}) ===")
    print(f"Transactions Count      : {len(monthly)}")
    print(f"Total Spent             : INR {total_spent:,.2f}")
    print(
        f"Highest Category        : {highest_cat} "
        f"(INR {cat_totals[highest_cat]:,.2f})"
    )
    print(f"Average per Day ({days_in_month}d)   : INR {avg_per_month_day:,.2f}")
    print(f"Average per Active Day  : INR {avg_per_active_day:,.2f} ({active_days} active days)")


def main() -> None:
    expenses = load_expenses()
    print(f"Loaded {len(expenses)} existing expenses from {CSV_FILE.name}.")

    while True:
        print("\n=== Expense Tracker Menu ===")
        print("1. Add an Expense")
        print("2. View All Expenses")
        print("3. View Total per Category")
        print("4. View Monthly Summary")
        print("5. Exit")

        choice = input("Choose an option (1-5): ").strip()
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_all_expenses(expenses)
        elif choice == "3":
            view_category_totals(expenses)
        elif choice == "4":
            view_monthly_summary(expenses)
        elif choice == "5":
            save_expenses(expenses)
            print(f"Saved {len(expenses)} expenses to {CSV_FILE.name}. Goodbye!")
            break
        else:
            print("Invalid choice. Please select an option from 1 to 5.")


if __name__ == "__main__":
    main()

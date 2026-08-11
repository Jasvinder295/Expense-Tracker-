"""
Personal Expense Tracker with Reports — Python CLI
No external API needed. Pure Python + CSV storage.
Run: python expense_tracker.py
"""

import csv
import os
import json
from datetime import datetime, date
from collections import defaultdict

# ─── CONFIG ───────────────────────────────────────────────────────────────────
DATA_FILE   = "expenses.csv"
BUDGET_FILE = "budgets.json"
CURRENCY    = "₹"

CATEGORIES = [
    "Food", "Transport", "Shopping", "Entertainment",
    "Health", "Utilities", "Education", "Rent", "Other"
]
# ──────────────────────────────────────────────────────────────────────────────


# ════════════════════════════════════════════════════════
#  FILE I/O
# ════════════════════════════════════════════════════════

def init_file():
    """Create CSV with headers if it doesn't exist."""
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=["id","date","category","amount","note"])
            writer.writeheader()


def load_expenses() -> list[dict]:
    with open(DATA_FILE, newline="") as f:
        return list(csv.DictReader(f))


def save_expense(expense: dict):
    with open(DATA_FILE, "a", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["id","date","category","amount","note"])
        writer.writerow(expense)


def overwrite_expenses(expenses: list[dict]):
    with open(DATA_FILE, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["id","date","category","amount","note"])
        writer.writeheader()
        writer.writerows(expenses)


def load_budgets() -> dict:
    if os.path.exists(BUDGET_FILE):
        with open(BUDGET_FILE) as f:
            return json.load(f)
    return {}


def save_budgets(budgets: dict):
    with open(BUDGET_FILE, "w") as f:
        json.dump(budgets, f, indent=2)


# ════════════════════════════════════════════════════════
#  CORE OPERATIONS
# ════════════════════════════════════════════════════════

def generate_id(expenses: list[dict]) -> int:
    return max((int(e["id"]) for e in expenses), default=0) + 1


def add_expense():
    print("\n  ── Add Expense ─────────────────────────")
    print("  Categories:")
    for i, cat in enumerate(CATEGORIES, 1):
        print(f"    {i}. {cat}", end="\t" if i % 3 != 0 else "\n")
    print()

    # Category
    while True:
        pick = input("  Choose category (1-9): ").strip()
        if pick.isdigit() and 1 <= int(pick) <= len(CATEGORIES):
            category = CATEGORIES[int(pick) - 1]
            break
        print("  [!] Enter a number between 1 and 9.")

    # Amount
    while True:
        amt = input(f"  Amount ({CURRENCY}): ").strip()
        try:
            amount = float(amt)
            if amount <= 0:
                raise ValueError
            break
        except ValueError:
            print("  [!] Enter a valid positive number.")

    # Date
    date_input = input("  Date (YYYY-MM-DD) or Enter for today: ").strip()
    if not date_input:
        expense_date = date.today().isoformat()
    else:
        try:
            datetime.strptime(date_input, "%Y-%m-%d")
            expense_date = date_input
        except ValueError:
            print("  [!] Invalid date. Using today.")
            expense_date = date.today().isoformat()

    note = input("  Note (optional): ").strip() or "-"

    expenses = load_expenses()
    expense = {
        "id":       generate_id(expenses),
        "date":     expense_date,
        "category": category,
        "amount":   round(amount, 2),
        "note":     note,
    }
    save_expense(expense)

    # Budget warning
    budgets = load_budgets()
    if category in budgets:
        month = expense_date[:7]
        spent = sum(
            float(e["amount"]) for e in load_expenses()
            if e["category"] == category and e["date"].startswith(month)
        )
        budget_limit = budgets[category]
        if spent > budget_limit:
            over = spent - budget_limit
            print(f"\n  ⚠️  Budget Alert! You've exceeded your {category} budget "
                  f"by {CURRENCY}{over:.2f} this month.")
        elif spent > budget_limit * 0.8:
            print(f"\n  ⚠️  Warning: You've used {spent/budget_limit*100:.0f}% "
                  f"of your {category} budget.")

    print(f"\n  ✅  Expense added → {category} | {CURRENCY}{amount:.2f} | {expense_date}")


def view_expenses(filter_month: str = None, filter_category: str = None):
    expenses = load_expenses()

    if filter_month:
        expenses = [e for e in expenses if e["date"].startswith(filter_month)]
    if filter_category:
        expenses = [e for e in expenses if e["category"].lower() == filter_category.lower()]

    if not expenses:
        print("\n  No expenses found.")
        return []

    print(f"\n{'─'*70}")
    print(f"  {'ID':<5} {'Date':<12} {'Category':<14} {'Amount':>10}  Note")
    print(f"{'─'*70}")
    total = 0
    for e in sorted(expenses, key=lambda x: x["date"], reverse=True):
        amt = float(e["amount"])
        total += amt
        print(f"  {e['id']:<5} {e['date']:<12} {e['category']:<14} "
              f"{CURRENCY}{amt:>9.2f}  {e['note']}")
    print(f"{'─'*70}")
    print(f"  {'TOTAL':<32} {CURRENCY}{total:>9.2f}")
    print(f"{'─'*70}\n")
    return expenses


def delete_expense():
    view_expenses()
    eid = input("  Enter ID to delete (or Enter to cancel): ").strip()
    if not eid:
        return
    expenses = load_expenses()
    updated = [e for e in expenses if str(e["id"]) != eid]
    if len(updated) == len(expenses):
        print("  [!] ID not found.")
    else:
        overwrite_expenses(updated)
        print(f"  ✅  Expense #{eid} deleted.")


def edit_expense():
    view_expenses()
    eid = input("  Enter ID to edit (or Enter to cancel): ").strip()
    if not eid:
        return
    expenses = load_expenses()
    match = next((e for e in expenses if str(e["id"]) == eid), None)
    if not match:
        print("  [!] ID not found.")
        return

    print(f"\n  Editing: {match['category']} | {CURRENCY}{match['amount']} | {match['date']}")
    print("  (Press Enter to keep current value)")

    new_amt = input(f"  New amount [{match['amount']}]: ").strip()
    if new_amt:
        try:
            match["amount"] = round(float(new_amt), 2)
        except ValueError:
            print("  [!] Invalid amount. Keeping original.")

    new_note = input(f"  New note [{match['note']}]: ").strip()
    if new_note:
        match["note"] = new_note

    overwrite_expenses(expenses)
    print("  ✅  Expense updated.")


# ════════════════════════════════════════════════════════
#  REPORTS & ANALYTICS
# ════════════════════════════════════════════════════════

def bar_chart(value: float, max_value: float, width: int = 30) -> str:
    filled = int((value / max_value) * width) if max_value > 0 else 0
    return "█" * filled + "░" * (width - filled)


def monthly_report():
    month = input("  Month (YYYY-MM) or Enter for current: ").strip()
    if not month:
        month = date.today().strftime("%Y-%m")

    expenses = load_expenses()
    monthly = [e for e in expenses if e["date"].startswith(month)]

    if not monthly:
        print(f"\n  No expenses found for {month}.")
        return

    # Group by category
    by_cat = defaultdict(float)
    for e in monthly:
        by_cat[e["category"]] += float(e["amount"])

    total = sum(by_cat.values())
    max_val = max(by_cat.values())
    budgets = load_budgets()

    print(f"\n{'═'*60}")
    print(f"  📊  Monthly Report — {month}")
    print(f"{'═'*60}")
    print(f"  {'Category':<14} {'Spent':>10}  {'%':>5}  Chart")
    print(f"{'─'*60}")

    for cat, amt in sorted(by_cat.items(), key=lambda x: x[1], reverse=True):
        pct = (amt / total) * 100
        bar = bar_chart(amt, max_val, 20)
        budget_info = ""
        if cat in budgets:
            used_pct = (amt / budgets[cat]) * 100
            status = "✅" if used_pct <= 80 else ("⚠️" if used_pct <= 100 else "🔴")
            budget_info = f" {status} {used_pct:.0f}% of budget"
        print(f"  {cat:<14} {CURRENCY}{amt:>9.2f}  {pct:>4.1f}%  {bar}{budget_info}")

    print(f"{'─'*60}")
    print(f"  {'TOTAL':<14} {CURRENCY}{total:>9.2f}")

    # Daily average
    days_in_month = len(set(e["date"] for e in monthly))
    print(f"  Daily Average : {CURRENCY}{total/days_in_month:.2f}  ({days_in_month} days with spending)")

    # Highest single expense
    biggest = max(monthly, key=lambda x: float(x["amount"]))
    print(f"  Biggest Spend : {CURRENCY}{float(biggest['amount']):.2f}  — {biggest['category']} ({biggest['note']})")
    print(f"{'═'*60}\n")


def category_report():
    category = input("  Category name: ").strip().title()
    if category not in CATEGORIES:
        print("  [!] Invalid category.")
        return

    expenses = [e for e in load_expenses() if e["category"] == category]
    if not expenses:
        print(f"\n  No expenses found for {category}.")
        return

    by_month = defaultdict(float)
    for e in expenses:
        by_month[e["date"][:7]] += float(e["amount"])

    total = sum(by_month.values())
    max_val = max(by_month.values())

    print(f"\n{'═'*55}")
    print(f"  📈  Category Report — {category}")
    print(f"{'═'*55}")
    for month, amt in sorted(by_month.items()):
        bar = bar_chart(amt, max_val, 20)
        print(f"  {month}   {CURRENCY}{amt:>9.2f}  {bar}")
    print(f"{'─'*55}")
    print(f"  Total : {CURRENCY}{total:.2f}   Avg/month: {CURRENCY}{total/len(by_month):.2f}")
    print(f"{'═'*55}\n")


def yearly_summary():
    year = input("  Year (YYYY) or Enter for current: ").strip()
    if not year:
        year = str(date.today().year)

    expenses = [e for e in load_expenses() if e["date"].startswith(year)]
    if not expenses:
        print(f"\n  No data for {year}.")
        return

    by_month = defaultdict(float)
    by_cat   = defaultdict(float)
    for e in expenses:
        by_month[e["date"][:7]] += float(e["amount"])
        by_cat[e["category"]]   += float(e["amount"])

    total    = sum(by_month.values())
    max_val  = max(by_month.values()) if by_month else 1

    print(f"\n{'═'*55}")
    print(f"  📅  Yearly Summary — {year}")
    print(f"{'═'*55}")
    for m in sorted(by_month):
        bar = bar_chart(by_month[m], max_val, 18)
        print(f"  {m}   {CURRENCY}{by_month[m]:>9.2f}  {bar}")
    print(f"{'─'*55}")
    print(f"  Annual Total : {CURRENCY}{total:.2f}")
    print(f"  Monthly Avg  : {CURRENCY}{total/12:.2f}")
    print(f"\n  Top Category : {max(by_cat, key=by_cat.get)}  ({CURRENCY}{max(by_cat.values()):.2f})")
    print(f"  Least Spent  : {min(by_cat, key=by_cat.get)}  ({CURRENCY}{min(by_cat.values()):.2f})")
    print(f"{'═'*55}\n")


def export_report():
    month = input("  Export month (YYYY-MM) or Enter for all: ").strip()
    expenses = load_expenses()
    if month:
        expenses = [e for e in expenses if e["date"].startswith(month)]
        filename = f"report_{month}.csv"
    else:
        filename = "report_all.csv"

    with open(filename, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["id","date","category","amount","note"])
        writer.writeheader()
        writer.writerows(expenses)

    print(f"  ✅  Exported {len(expenses)} records to '{filename}'")


# ════════════════════════════════════════════════════════
#  BUDGET MANAGER
# ════════════════════════════════════════════════════════

def manage_budgets():
    budgets = load_budgets()
    print("\n  ── Budget Manager ──────────────────────")
    print("  Current Budgets:")
    if budgets:
        for cat, limit in budgets.items():
            print(f"    {cat:<14}: {CURRENCY}{limit:.2f}/month")
    else:
        print("    None set.")

    print("\n  1. Set a budget   2. Remove a budget   3. Back")
    action = input("  Choice: ").strip()

    if action == "1":
        print("  Categories:", ", ".join(CATEGORIES))
        cat = input("  Category: ").strip().title()
        if cat not in CATEGORIES:
            print("  [!] Invalid category.")
            return
        try:
            limit = float(input(f"  Monthly limit ({CURRENCY}): ").strip())
            budgets[cat] = limit
            save_budgets(budgets)
            print(f"  ✅  Budget set: {cat} → {CURRENCY}{limit:.2f}/month")
        except ValueError:
            print("  [!] Invalid amount.")

    elif action == "2":
        cat = input("  Category to remove: ").strip().title()
        if cat in budgets:
            del budgets[cat]
            save_budgets(budgets)
            print(f"  ✅  Budget for {cat} removed.")
        else:
            print("  [!] No budget set for that category.")


# ════════════════════════════════════════════════════════
#  SEARCH
# ════════════════════════════════════════════════════════

def search_expenses():
    keyword = input("  Search by note/category keyword: ").strip().lower()
    expenses = load_expenses()
    results = [
        e for e in expenses
        if keyword in e["note"].lower() or keyword in e["category"].lower()
    ]
    if results:
        view_expenses()
        print(f"  Found {len(results)} matching expenses.")
    else:
        print("  No matches found.")


# ════════════════════════════════════════════════════════
#  MAIN MENU
# ════════════════════════════════════════════════════════

def main():
    init_file()
    print("\n╔══════════════════════════════════════════╗")
    print("║   💰  Personal Expense Tracker & Reports  ║")
    print("╚══════════════════════════════════════════╝")

    while True:
        # Quick stats header
        expenses = load_expenses()
        this_month = date.today().strftime("%Y-%m")
        month_total = sum(float(e["amount"]) for e in expenses if e["date"].startswith(this_month))
        today_total = sum(float(e["amount"]) for e in expenses if e["date"] == date.today().isoformat())
        print(f"\n  📌  This Month: {CURRENCY}{month_total:.2f}   "
              f"Today: {CURRENCY}{today_total:.2f}   "
              f"Records: {len(expenses)}")

        print("\n  ── Menu ────────────────────────────────────")
        print("  1. ➕  Add expense")
        print("  2. 📋  View all expenses")
        print("  3. 🗓️   View by month")
        print("  4. 🏷️   View by category")
        print("  5. ✏️   Edit expense")
        print("  6. 🗑️   Delete expense")
        print("  7. 🔍  Search expenses")
        print("  8. 📊  Monthly report")
        print("  9. 📈  Category trend report")
        print(" 10. 📅  Yearly summary")
        print(" 11. 💾  Export to CSV")
        print(" 12. 🎯  Manage budgets")
        print(" 13. 🚪  Exit")
        print("  ────────────────────────────────────────────")

        choice = input("  Choice: ").strip()

        if   choice == "1":  add_expense()
        elif choice == "2":  view_expenses()
        elif choice == "3":
            m = input("  Month (YYYY-MM): ").strip()
            view_expenses(filter_month=m)
        elif choice == "4":
            print("  Categories:", ", ".join(CATEGORIES))
            c = input("  Category: ").strip()
            view_expenses(filter_category=c)
        elif choice == "5":  edit_expense()
        elif choice == "6":  delete_expense()
        elif choice == "7":  search_expenses()
        elif choice == "8":  monthly_report()
        elif choice == "9":  category_report()
        elif choice == "10": yearly_summary()
        elif choice == "11": export_report()
        elif choice == "12": manage_budgets()
        elif choice == "13":
            print("\n  Stay on budget! 💸\n")
            break
        else:
            print("  [!] Invalid choice.")


if __name__ == "__main__":
    main()

# 💰 Personal Expense Tracker with Reports

A **command-line expense tracker** built in pure Python — no external libraries, no database setup, just simple CSV/JSON storage. Add expenses, set category budgets, and generate visual (ASCII bar chart) reports, all from your terminal.

---

## 📌 What This Project Does

This tool helps a user:
- Log daily expenses under fixed categories (Food, Rent, Transport, etc.)
- Track monthly spending against self-set budgets
- View spending trends by month, category, or year
- Export data to CSV for backup or further analysis

It's designed as a lightweight alternative to spreadsheet-based expense tracking — everything runs locally, and all data is stored in two simple files (`expenses.csv` and `budgets.json`).

---

## ✨ Features

- ➕ **Add Expense** — category, amount, date (or defaults to today), and an optional note
- 📋 **View Expenses** — see all records, or filter by month/category
- ✏️ **Edit / 🗑️ Delete** — update or remove any expense by its ID
- 🔍 **Search** — find expenses by keyword (matches note or category)
- 📊 **Monthly Report** — category-wise breakdown with % share and ASCII bar charts
- 📈 **Category Trend Report** — see how one category's spending changed month-over-month
- 📅 **Yearly Summary** — full-year overview with top and least spent categories
- 🎯 **Budget Manager** — set a monthly limit per category, get automatic alerts at 80% and 100% usage
- 💾 **CSV Export** — export all data, or just a specific month's data
- 📌 **Live Dashboard** — every time the menu loads, it shows today's and this month's total spend

---

## 🛠️ Tech Stack

- **Language:** Python 3.10+ (uses type hints like `list[dict]`)
- **Storage:** CSV (`expenses.csv`) + JSON (`budgets.json`) — no database required
- **Libraries used:** Only Python's standard library
  - `csv` — reading/writing expense records
  - `json` — storing budget limits
  - `datetime` / `date` — handling dates
  - `collections.defaultdict` — grouping expenses for reports

---

## 🚀 How to Run

1. **Prerequisites:** Make sure Python 3.10 or newer is installed
   ```bash
   python --version
   ```
2. **Download** the `expense_tracker.py` file
3. **Run the script**
   ```bash
   python expense_tracker.py
   ```
4. Two files will be auto-created in the same folder the first time you run it:
   - `expenses.csv` → stores every expense record
   - `budgets.json` → stores your category-wise budget limits

No installation, no setup — just run and start tracking.

---

## 📂 File Structure

```
expense-tracker/
├── expense_tracker.py   # main script — all logic lives here
├── expenses.csv         # auto-generated — stores expense records
└── budgets.json         # auto-generated — stores category budgets
```

---

## 🧭 Menu Options

| # | Option | What it does |
|---|--------|---------------|
| 1 | Add expense | Log a new expense with category, amount, date, note |
| 2 | View all expenses | Lists every recorded expense |
| 3 | View by month | Filter expenses for a specific `YYYY-MM` |
| 4 | View by category | Filter expenses for one category |
| 5 | Edit expense | Update amount/note of an existing entry |
| 6 | Delete expense | Remove an entry by ID |
| 7 | Search expenses | Search by keyword in note/category |
| 8 | Monthly report | Category-wise spend breakdown + bar chart |
| 9 | Category trend report | Month-by-month trend for one category |
| 10 | Yearly summary | Full year overview with top/least categories |
| 11 | Export to CSV | Save all or one month's data as a `.csv` file |
| 12 | Manage budgets | Set or remove monthly budget limits |
| 13 | Exit | Closes the program |

---

## 🧪 Sample Usage

```
📌  This Month: ₹0.00   Today: ₹0.00   Records: 0

── Menu ────────────────────────────────────
1. ➕  Add expense
...
Choice: 1

Choose category (1-9): 1        # Food
Amount (₹): 250
Date (YYYY-MM-DD) or Enter for today:
Note (optional): Lunch with friends

✅  Expense added → Food | ₹250.00 | 2026-08-11
```

Then choosing **option 8 (Monthly Report)** shows a category-wise breakdown with percentage share and a bar chart — plus budget status if a limit is set for that category.

---

## 💡 Why This Project

Built to practice:
- File-based data persistence (CSV + JSON) without a database
- Clean CLI UX design (menus, input validation, formatted tables)
- Data aggregation and reporting logic using `defaultdict` and sorting
- Writing readable, modular Python functions grouped by responsibility

---

## 🔮 Possible Future Improvements

- Migrate storage from CSV/JSON to SQLite for better querying
- Add a simple GUI (Tkinter) or web interface (Flask)
- Multi-currency support
- Recurring expense tracking (subscriptions, rent, etc.)
- Data visualization with `matplotlib` instead of ASCII bars

---

## 👤 Author

**Jasvinder Singh**
Built as a personal project to strengthen Python fundamentals — file handling, CLI design, and data reporting.

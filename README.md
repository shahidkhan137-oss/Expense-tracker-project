# Personal Expense Tracker

A command-line expense tracker built in Python using Object-Oriented Programming. It is my capstone project for the Python course at K.R. Mangalam University.

## Features
- Reads expenses from a CSV file
- Month-wise report with total spend and category breakdown (with % share)
- Payment mode summary (UPI / Cash / Card)
- Add new expenses directly from the menu, saved to the CSV

## Concepts Used
- Classes and objects (`ExpenseTracker`)
- File handling with the `csv` module (`DictReader`, `writer`)
- `defaultdict` for grouping and totals
- String slicing, sorting with `lambda`, f-string formatting

## How to Run
1. Make sure Python 3 is installed
2. Keep `daily_expenses_3_months.csv` in the same folder as the script
3. Run:
   ```
   python expense_tracker.py
   ```

## CSV Format

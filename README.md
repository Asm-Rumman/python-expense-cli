# Python Expense CLI

Command-line expense tracker with categories and summaries.

## Features
- Add expenses with an amount, category and optional note
- List all expenses and delete one by its id
- Summary of totals per category, largest first
- Data is stored in a plain expenses.json file next to the script

## How to run
Needs Python 3.8+ and no extra packages.

~~~
python expense.py add 250 food "Lunch"
python expense.py add 40 transport "Bus fare"
python expense.py list
python expense.py summary
python expense.py delete 2
~~~

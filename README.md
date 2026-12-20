# CodeAlpha Stock Portfolio Tracker

A stock portfolio tracker written in Python for my CodeAlpha Python Programming Internship (Task 2).

## Features
- Stock prices (in South African rand) are stored in a dictionary in the code (no internet needed)
- Menu: add a stock, remove a stock, view the portfolio, or exit
- Enter a stock name and the number of shares; adding the same stock again increases its quantity
- Shows the portfolio value so far after every stock you add
- Report shows each holding's value and its percentage of the portfolio, the total investment value and the biggest holding
- Unknown stocks, invalid quantities and invalid menu options are rejected with a message
- Save the report as a text file (`portfolio.txt`) or a CSV file (`portfolio.csv`) that opens in Excel

## How to run
```
python stock_tracker.py
```

## Example
```
===== MENU =====
1. Add a stock
2. Remove a stock
3. View portfolio
4. Exit
Choose an option: 3

--- Your portfolio ---
AAPL: 15 x R180 = R2,700.00 (73.0%)
TSLA: 4 x R250 = R1,000.00 (27.0%)
Total investment value: R3,700.00
Biggest holding: AAPL (R2,700.00)
```

## Concepts used
Dictionaries (prices and holdings), functions with return values, a menu loop with `while` and `if / elif / else`, `for` loops with `.items()`, input and output, basic arithmetic and percentages, f-strings with number formatting, string methods (`upper`, `strip`, `isdigit`, `join`), `del` to remove from a dictionary, and writing text and CSV files with `open()`.

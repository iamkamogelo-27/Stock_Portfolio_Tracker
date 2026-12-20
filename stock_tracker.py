# CodeAlpha Task 2: Stock Portfolio Tracker
# Add the stocks you own and how many shares of each.
# The program works out the value of each holding, its share of the portfolio
# and the total investment. You can remove stocks and save the report.
# The prices are fixed in a dictionary (no internet needed).

# Hardcoded stock prices (in South African rand)
prices = {
    "AAPL": 180,
    "TSLA": 250,
    "MSFT": 400,
    "GOOGL": 140,
    "AMZN": 170,
}

portfolio = {}      # the user's holdings: stock name -> number of shares


def calculate_total():
    """Return the total value of the whole portfolio."""
    total = 0
    for stock, quantity in portfolio.items():
        total += prices[stock] * quantity
    return total


def build_report():
    """Return the report as a list of text lines."""
    total = calculate_total()
    lines = []
    biggest = ""            # name of the most valuable holding
    biggest_value = 0

    for stock, quantity in portfolio.items():
        value = prices[stock] * quantity                # price x shares
        percent = value / total * 100                   # share of the whole portfolio
        lines.append(f"{stock}: {quantity} x R{prices[stock]} = R{value:,.2f} ({percent:.1f}%)")

        if value > biggest_value:                       # keep track of the largest holding
            biggest_value = value
            biggest = stock

    lines.append(f"Total investment value: R{total:,.2f}")
    lines.append(f"Biggest holding: {biggest} (R{biggest_value:,.2f})")
    return lines


def show_prices():
    print("\nAvailable stocks:")
    for stock, price in prices.items():
        print(f"- {stock}: R{price}")


def show_portfolio():
    if len(portfolio) == 0:
        print("\nYour portfolio is empty.")
        return
    print("\n--- Your portfolio ---")
    for line in build_report():
        print(line)


def add_stock():
    show_prices()
    stock = input("\nStock name: ").upper().strip()

    if stock not in prices:
        print("Sorry, that stock is not available.")
        return

    quantity_text = input(f"How many {stock} shares? ").strip()

    # isdigit() is True only for whole numbers like 5 (not for text, decimals or negatives)
    if not quantity_text.isdigit() or int(quantity_text) == 0:
        print("Please enter a whole number greater than 0.")
        return

    quantity = int(quantity_text)
    # If the stock was already added, add to its quantity; otherwise start from 0
    portfolio[stock] = portfolio.get(stock, 0) + quantity
    print(f"Added {quantity} {stock}.")
    print(f"Portfolio value so far: R{calculate_total():,.2f}")


def remove_stock():
    if len(portfolio) == 0:
        print("\nYour portfolio is empty, so there is nothing to remove.")
        return

    print("\nYou currently hold:", ", ".join(portfolio.keys()))
    stock = input("Which stock do you want to remove? ").upper().strip()

    if stock in portfolio:
        del portfolio[stock]            # delete the whole holding
        print(f"Removed {stock}.")
    else:
        print("You do not hold that stock.")


def save_report():
    """Ask how to save the report, then write it to a file."""
    print("\nSave the report as:")
    print("1. Text file (portfolio.txt)")
    print("2. CSV file (portfolio.csv), which opens in Excel")
    print("3. Do not save")
    choice = input("Choose an option: ").strip()

    if choice == "1":
        with open("portfolio.txt", "w") as file:        # "w" = write (creates or replaces the file)
            file.write("Stock Portfolio\n")
            file.write("\n".join(build_report()))
        print("Saved to portfolio.txt")

    elif choice == "2":
        total = calculate_total()
        with open("portfolio.csv", "w") as file:
            file.write("Stock,Shares,Price,Value,Share of portfolio (%)\n")
            for stock, quantity in portfolio.items():
                value = prices[stock] * quantity
                percent = value / total * 100
                file.write(f"{stock},{quantity},{prices[stock]},{value},{percent:.1f}\n")
            file.write(f"Total,,,{total},100.0\n")
        print("Saved to portfolio.csv")

    else:
        print("Not saved.")


# ---- Main program ----
print("Welcome to the Stock Portfolio Tracker!")

while True:                             # the menu keeps coming back until the user exits
    print("\n===== MENU =====")
    print("1. Add a stock")
    print("2. Remove a stock")
    print("3. View portfolio")
    print("4. Exit")
    choice = input("Choose an option: ").strip()

    if choice == "1":
        add_stock()
    elif choice == "2":
        remove_stock()
    elif choice == "3":
        show_portfolio()
    elif choice == "4":
        show_portfolio()
        if len(portfolio) > 0:
            save_report()
        print("\nThank you for using the Stock Portfolio Tracker!")
        break
    else:
        print("Invalid option. Please choose 1, 2, 3 or 4.")

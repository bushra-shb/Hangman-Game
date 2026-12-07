# Stock Portfolio Tracker

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 400,
    "AMZN": 190
}

portfolio = {}
total_investment = 0

print("================================")
print("     STOCK PORTFOLIO TRACKER")
print("================================")

print("\nAvailable Stocks:")

for stock, price in stock_prices.items():
    print(f"{stock}: ${price}")

while True:

    stock_name = input(
        "\nEnter stock name (or 'done' to finish): "
    ).upper().strip()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("Stock not available!")
        continue

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be positive!")
            continue

    except ValueError:
        print("Please enter a valid number!")
        continue

    portfolio[stock_name] = (
        portfolio.get(stock_name, 0) + quantity
    )

    print("Stock added successfully!")

print("\n========== PORTFOLIO SUMMARY ==========")

for stock, quantity in portfolio.items():

    price = stock_prices[stock]
    investment = price * quantity

    total_investment += investment

    print(f"{stock}: {quantity} shares")
    print(f"Price: ${price}")
    print(f"Investment: ${investment}")

print("---------------------------------------")
print(f"Total Investment: ${total_investment}")
print("=======================================")

# Save result in a text file

with open("portfolio.txt", "w") as file:

    file.write("STOCK PORTFOLIO SUMMARY\n")

    for stock, quantity in portfolio.items():
        investment = stock_prices[stock] * quantity

        file.write(
            f"{stock}: {quantity} shares = ${investment}\n"
        )

    file.write(
        f"\nTotal Investment: ${total_investment}"
    )

print("\nPortfolio saved in portfolio.txt")
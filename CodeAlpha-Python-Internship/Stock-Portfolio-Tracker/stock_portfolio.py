print("=" * 40)
print("       STOCK PORTFOLIO TRACKER")
print("=" * 40)

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 185
}

portfolio = {}
total_investment = 0

print("\nAvailable Stocks:")
for stock, price in stock_prices.items():
    print(f"{stock}: ${price}")

print("\nEnter the stocks you want to buy.")
print("Type 'done' when you have finished.\n")

while True:
    stock_name = input("Enter stock name: ").upper()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("❌ Stock not available. Please choose from the listed stocks.")
        continue

    try:
        quantity = int(input(f"Enter quantity of {stock_name}: "))

        if quantity <= 0:
            print("❌ Quantity must be greater than 0.")
            continue

    except ValueError:
        print("❌ Please enter a valid number.")
        continue

    investment = stock_prices[stock_name] * quantity

    portfolio[stock_name] = portfolio.get(stock_name, 0) + quantity
    total_investment += investment

    print(f"✅ Added {quantity} share(s) of {stock_name}.")
    print(f"   Investment: ${investment:.2f}\n")


print("\n" + "=" * 40)
print("          PORTFOLIO SUMMARY")
print("=" * 40)

if portfolio:
    for stock, quantity in portfolio.items():
        value = stock_prices[stock] * quantity
        print(f"{stock}: {quantity} share(s) = ${value:.2f}")

    print("-" * 40)
    print(f"TOTAL INVESTMENT: ${total_investment:.2f}")
else:
    print("No stocks were added.")

print("=" * 40)
print("Thank you for using Stock Portfolio Tracker! 📈")
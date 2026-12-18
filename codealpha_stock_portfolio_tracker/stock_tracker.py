# Stock Portfolio Tracker

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 400
}

portfolio = {}
total_investment = 0

print("Welcome to Stock Portfolio Tracker")

n = int(input("Enter number of stocks: "))

for i in range(n):
    name = input("Enter stock name: ").upper()
    quantity = int(input("Enter quantity: "))

    if name in stock_prices:
        value = stock_prices[name] * quantity
        portfolio[name] = quantity
        total_investment += value

        print("Stock value:", value)
    else:
        print("Stock not available!")

print("\nYour Portfolio:", portfolio)
print("Total Investment Value:", total_investment)

# Save result in a text file

with open("portfolio.txt", "w") as file:
    file.write("Stock Portfolio\n")
    file.write(str(portfolio) + "\n")
    file.write("Total Investment: " + str(total_investment))

print("Result saved successfully!")
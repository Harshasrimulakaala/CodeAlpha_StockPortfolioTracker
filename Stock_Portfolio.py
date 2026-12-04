# Stock Portfolio Tracker

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 300,
    "AMZN": 190
}

total_investment = 0

print("================================")
print("   STOCK PORTFOLIO TRACKER")
print("================================")

n = int(input("Enter number of stocks: "))

for i in range(n):

    stock_name = input("\nEnter stock name: ").upper()
    quantity = int(input("Enter quantity: "))

    if stock_name in stock_prices:

        price = stock_prices[stock_name]
        investment = price * quantity

        total_investment += investment

        print("Stock Name:", stock_name)
        print("Stock Price:", price)
        print("Quantity:", quantity)
        print("Investment Value:", investment)

    else:
        print("Stock not available!")

print("\n================================")
print("Total Investment:", total_investment)
print("================================")

# Save result in a text file

with open("portfolio.txt", "w") as file:
    file.write("STOCK PORTFOLIO TRACKER\n")
    file.write("Total Investment: " + str(total_investment))

print("Portfolio saved successfully!")

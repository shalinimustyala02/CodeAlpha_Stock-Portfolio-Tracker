stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "AMZN": 130,
    "MSFT": 320
}

print("\nWelcome to the Stock Portfolio Tracker!\n")

total_value = 0
investment_summary = ""
while True:
    stock = input("Enter Stock Symbol (AAPL / TSLA / GOOG / AMZN / MSFT): ").upper()
    if stock not in stock_prices:
        print("Invalid stock name! Please choose from the given options.\n")
        continue
    try:
        quantity = int(input(f"Enter number of shares for {stock}: "))
    except ValueError:
        print("Invalid quantity! Please enter a valid number.\n")
        continue
    price = stock_prices[stock]
    value = price * quantity
    total_value += value
    investment_summary += f"{stock}: {quantity} shares × ${price} = ${value}\n"
    more = input("Do you want to add another stock? (yes/no): ").lower()
    if more != "yes":
        break
print("\n-------------------------------------")
print("Investment Summary")
print("-------------------------------------")
print(investment_summary)
print(f"Total Portfolio Value: ${total_value}")
print("-------------------------------------")
save = input("\nDo you want to save this summary to a text file? (yes/no): ").lower()
if save == "yes":
    file_name = "portfolio_summary.txt"
    with open(file_name, "w") as file:
        file.write("------- Stock Portfolio Summary -------\n\n")
        file.write(investment_summary)
        file.write(f"\nTotal Portfolio Value: ${total_value}\n")

    print(f"Summary saved successfully as '{file_name}'")

else:
    print("Summary not saved.")

print("\nProgram Completed Successfully!")
# This will calculate the total price of the combined items, the average costs, and the total number of items 



prices = []
while True:
    price = float(input("Enter the price of the item (or 0 to finish): "))
    if price == 0:
        break
    elif price < 0:
        print("Price cannot be negative. Please enter a valid price.")
    else:
        prices.append(price)
if prices:
    total_purchase = sum(prices)
    average_cost = total_purchase / len(prices)
    number_of_items = len(prices)
    print(f"Total purchase amount: ${total_purchase:.2f}")
    print(f"Average item cost: ${average_cost:.2f}")
    print(f"Number of items bought: {number_of_items}")
else:    print("No items were entered.")

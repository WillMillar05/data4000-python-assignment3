# Port dictionary

def main():
    portfolio = {
        "AAPL": {"shares": 10, "price": 150.0},
        "GOOG": {"shares": 5, "price": 1000.0},
        "TSLA": {"shares": 8, "price": 700.0},
        "AMZN": {"shares": 3, "price": 2000.0},
    }
    total_value = 0.0

    print("initial portfolio:")
    print("------------------")

    for stock, data in portfolio.items():
        stock_value = data["shares"] * data["price"]
        print(f"{stock}: ${stock_value:.2f}")
        total_value += stock_value

    print("------------------")
    print(f"Total portfolio value: ${total_value:.2f}")

if __name__ == "__main__":
    main()
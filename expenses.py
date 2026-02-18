# data 
def main():
    expenses = {
        "Travel": [500, 200],
        "Meals": [40, 60, 30],
        "Supplies": [100]
    }

    grand_total = 0 

    print("Expense Summary Report")
    print("----------------------")

    # outer loop - categories
    for category, amounts in expenses.items():
        category_Total = 0 
        # inner loop - indidivual expenses 
        for amount in amounts:
            category_Total += amount

        print(f"{category}: ${category_Total:.2f}")
        grand_total += category_Total

    print("----------------------")
    print(f"Grand Total: ${grand_total:.2f}")
if __name__ == "__main__":    main()

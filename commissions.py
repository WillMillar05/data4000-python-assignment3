# sales data 

def main ():
    sales = {"Alice": 5000, "Bob": 7000, "Carol": 2000}

# function to calculate commission
    def calculate_commission(sales):
        return amount * 0.10
    
# dictionary of commissions
    commissions = {}
    for employee, amount in sales.items():
        commissions[employee] = calculate_commission(amount) 

# sort employees by amount of commission 
    sorted_leaderboard = sorted(commissions.items(), key=lambda x: x[1], reverse=True)

# leaderboard
    print("Commission Leaderboard:")
    print("---------------------")

    rank = 1 
    for employee, commission in sorted_leaderboard:
        print(f"{rank}. {employee}: ${commission:.2f}")
        rank += 1
if __name__ == "__main__":    main()

    
    
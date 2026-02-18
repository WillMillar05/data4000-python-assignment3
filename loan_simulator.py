def loan_payment():

    # user input 
    loan_amount = float(input("Enter the loan amount:"))
    annual_rate = float(input("Enter annual interest rate (%): "))
    monthly_payment = float(input("Enter monthly payment amount:"))

    monthly_rate = annual_rate / 100 / 12
    balance = loan_amount
    month = 0

    # prevent infiiante loop if payment is too small 
    if monthly_payment <= balance * monthly_rate:
        print("Monthly payment is too low to ever pay off the loan.")
        return

    # sim repayment 
    while balance > 0: 
        interest = balance * monthly_rate
        balance += interest - monthly_payment
        month += 1

        if balance < 0: 
            balance = 0

    print(f"Loan paid off in {month} months.")

# Run
loan_payment()


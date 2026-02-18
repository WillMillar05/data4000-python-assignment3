# user input 
initial_amount = float(input("Enter the initial amount: "))
growth_rate = float(input("Enter the growth rate (%): "))

# convert growth percentage to decimal

growth_rate /= 100

print("\nYearly Growth Projection:")
print("--------------------")
print("Year\tinitial_amount")

# Revenue + 10 years
for year in range(1, 11):
    initial_amount *= (1 + growth_rate)
    print(f"{year}\t{initial_amount:.2f}")

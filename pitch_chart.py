# proj. revenues 
revenues = [30000, 50000, 80000]

print("Projected Revenue Bar Chart")
print("--------------------")
for i in range(len(revenues)):
    year = i + 1 

    # scale revenues down 

    bar_length = revenues[i] //10000

    bar = ""

    # nested loop to create bar
    for _ in range(bar_length):
        bar += "#"

    print(f"Year {year}: {bar}")
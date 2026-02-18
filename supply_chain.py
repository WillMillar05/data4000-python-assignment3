warehouses = [
    {"name": "Warehouse A", "inventory": {"apples": 100, "bananas": 150}},
    {"name": "Warehouse B", "inventory": {"apples": 200, "bananas": 100}},
]

# outer loop 

total_inventory = {}
for warehouse in warehouses:
    # inner loop 
    for product, quantity in warehouse ["inventory"].items():
       
        if product in total_inventory:
            total_inventory[product] += quantity
        else:
            total_inventory[product] = quantity

# print results 
print("Total Inventory:")
print("--------------------")

for product, total in total_inventory.items():
    print(f"{product}: {total}")
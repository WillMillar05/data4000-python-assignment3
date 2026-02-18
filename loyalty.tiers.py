# customer purchase data 
customer = {
    "Alice": 750,
    "Bob": 1200,
    "Charlie": 5200,
    "David": 3000,
    "Emma": 4500            
}
# tier counter 
tiers = {
    "Bronze": 0,
    "Silver": 0,
    "Gold": 0
}

# assign tiers
for name, amount in customer.items():
    if amount < 1000:
        tiers["Bronze"] += 1
    elif amount < 5000:
        tiers["Silver"] += 1
    else:
        tiers["Gold"] += 1

# print results
print("Loyalty Tiers:")
print("--------------------")
for tier, count in tiers.items():
    print(f"{tier}: {count} customers")
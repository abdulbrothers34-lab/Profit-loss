# Cost Price and Selling Price
cost_price = 100
selling_price = 120

# Check profit or loss
if selling_price > cost_price:
    profit = selling_price - cost_price
    print("Profit of", profit, "Rs")
elif selling_price < cost_price:
    loss = cost_price - selling_price
    print("Loss of", loss, "Rs")
else:
    print("No profit, no loss")

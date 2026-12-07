actual_cost = float(input("Please Enter the Actual Product Price: "))
sale_price = float(input("Please Enter the Sale Price: "))

if (sale_price > actual_cost):
    amount = sale_price - actual_cost
    print("Total Profit = {0}".format(amount))
else:
    print("No Profit!")

bill_amount = float(input("How much is the bill? "))
paid = float(input("How much did you pay? "))

def total_due():
    total = paid - bill_amount
    if total > 0:
        print("Cashier owes you $", total)
    elif total < 0:
        print("I owe cashier $", abs(total))
    else: 
        print("Bill is paid off")
total_due()
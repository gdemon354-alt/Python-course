number = int(input("Enter a number: "))

temp=number
reverse=0
digit = temp % 10
print("Last digit", digit)

while temp>0:
    digit = temp % 10
    reverse = reverse * 10 + digit
    temp //= 10

print("Reverse of", number, "is", reverse)
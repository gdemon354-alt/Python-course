number = int(input("Enter a number: "))
b=""
while number>0:
    rem = number % 2
    b=str(rem)+b
    number=number//2
print(b)
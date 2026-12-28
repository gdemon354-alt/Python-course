def add(P, Q):
    return P+Q
def subtract(P, Q):
    return P-Q
def multiply(P, Q):
    return P*Q
def divide(P, Q):
    return P/Q

print("Please select an option")
print("a. add")
print("b. subtract")
print("c. multiply")
print("d. divide")

option = input("Choose an option: ")

num_1 = int(input("Choose your first number: "))
num_2 = int(input("Choose your second number: "))

if option == "a":
    print(num_1, "+" ,num_2, "=", add(num_1,num_2))

elif option == "b":
    print(num_1, "-" ,num_2, "=", subtract(num_1,num_2))

elif option == "c":
    print(num_1, "*" ,num_2, "=", multiply(num_1,num_2))

elif option == "d":
    print(num_1, "/" ,num_2, "=", divide(num_1,num_2))
else:
    print("This an invalid option")
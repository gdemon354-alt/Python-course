print("Mirrored Half Pyramid Pattern of Stars (*):")
n = int(input("Enter the number of rows: "))

for i in range(n):
    # Print leading spaces first
    for s in range(n - i - 1):
        print(" ", end="")
    
    # Print stars
    for j in range(i + 1):
        print("*", end="")
        
    print()
height = float(input("Enter your height:"))
weight = float(input("Enter you weight"))

BMI = weight/(height/100)**2

print("Your BMI is", BMI)

if BMI <= 18.4:
    print("You are skinny")
elif BMI <= 24.9:
    print("You are healthy")
elif BMI <= 29.9:
    print("You are starting to get fatter")
elif BMI <= 34.9:
    print("You are fat")
elif BMI <= 39.9:
    print("You are soo fat even Caseoh is skinnier")
else:
    print("You have a high risk of diabetes")
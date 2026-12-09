medical_cause = input("Did you have a medical cause? (Y/N):").strip().upper()

if medical_cause == 'Y':
    print("You are allowed")

else: 
    attendence = int(input("Enter your attendance: "))


    if attendence >=75:
        print("You are allowed to take the exam")
    else:
        print("You can't take the exam")
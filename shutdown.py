def shutdown():
    choice = input("Do you want to shut down the system? ")

    if choice == "Yes":
        print("Shutting down")
    elif choice == "no":
        print("Abort shut down")
    else:
        print("Sorry")
shutdown()
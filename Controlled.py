def sample():
    print("Welcome to Janahita\n")
    print("Press 1 to call function again")
    print("Press 0 to exit\n")
    
    choice = int(input("Enter your choice: "))
    if choice == 1:
        sample()
    else:
        exit(0)

sample()

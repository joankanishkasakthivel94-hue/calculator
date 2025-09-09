def calculator():
    while True:
        print("\nSimple Calculator")
        print("Select Operation:")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Exit")
        
        choice = input("Enter your choice (1 to 5): ")

        if choice not in ["1", "2", "3", "4", "5"]:
            print("Invalid operation! Please choose 1, 2, 3, 4 or 5.")
            continue

        if choice == "5":
            print("Exiting calculator....")
            break
        try:
            n1 = float(input("Enter the first number: "))
            n2 = float(input("Enter the second number: "))
        except ValueError:
            print("Invalid input! Please enter numbers only.")
            continue

        if choice == "1":
            print("Result =", n1 + n2)
        elif choice == "2":
            print("Result =", n1 - n2)
        elif choice == "3":
            print("Result =", n1 * n2)
        elif choice == "4":
            if n2 != 0:
                print("Result =", n1 / n2)
            else:
                print("ERROR: Division by Zero is not allowed")

calculator()

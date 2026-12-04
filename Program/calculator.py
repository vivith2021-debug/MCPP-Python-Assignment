while True:
    print("/n Menu Driven Program")
    print("1. Addition")    
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")
    choice = input("Enter your choice (1-5): ")
    if choice == '1':
        num1 = float(input("Enter first number1: "))
        num2 = float(input("Enter second number2: "))
        result = num1 + num2
        print(f"The result of addition is: {result}")
    elif choice == '2':
        num1 = float(input("Enter first number1: "))
        num2 = float(input("Enter second number2: "))
        result = num1 - num2
        print(f"The result of subtraction is: {result}")
    elif choice == '3':
        num1 = float(input("Enter first number1: "))
        num2 = float(input("Enter second number2: "))
        result = num1 * num2
        print(f"The result of multiplication is: {result}")
    elif choice == '4':
        num1 = float(input("Enter first number1: "))
        num2 = float(input("Enter second number2: "))
        if num2 != 0:
            result = num1 / num2
            print(f"The result of division is: {result}")
        else:
            print("Error: Division by zero is not allowed.")
    elif choice == '5':
        print("Exiting the program.")
        break
    else:
        print("Invalid choice. Please enter a valid option (1-5).")

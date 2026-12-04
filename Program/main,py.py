import mymath
while True:
    print("Choose an operation:")
    print("1. Factorial")
    print("2. Prime Check")
    print("3. Reverse Number")
    print("4. Exit")
    choice = input("Enter your choice (1-4): ")
    if choice == '1':
        num = int(input("Enter a non-negative integer: "))
        print(f"The factorial of {num} is {mymath.factorial(num)}.")
    elif choice == '2':
        num = int(input("Enter an integer: "))
        if mymath.prime(num):
            print(f"{num} is a prime number.")
        else:
            print(f"{num} is not a prime number.")
    elif choice == '3':
        num = int(input("Enter an integer: "))
        print(f"The reverse of {num} is {mymath.reverse_number(num)}.")
    elif choice == '4':
        print("Exiting the program.")
        break

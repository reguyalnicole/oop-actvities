

while True:
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")
    
    choice = input("Enter operation:")

    if choice == "5":
        break

    
    if choice not in ["1", "2", "3", "4"]:
        print("Invalid choice. Please try again.")
        continue

    a = float(input("Enter first number:"))
    b = float(input("Enter second number:"))


    if choice == '1':
        print(a + b)

    elif choice == '2':
        print(a - b)

    elif choice == '3':
        print(a * b)

    elif choice == '4':
        if b != 0:
            print(a / b)
        else:
            print("Math error")
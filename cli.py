def add (a,b):
    return a + b

def subtract (a,b):
    return a - b

def multiply (a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error cannot be divided by 0"
    else:
        return a / b


while True:
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")


    choice = input("Select an operation: ")

    if choice == "5":
        print("Calculator closed")
        break

    elif choice not in ["1", "2", "3", "4", "5"]:
        print("Invalid choice, Please try again")
        continue

    num1 = float(input("Enter your first number: "))
    num2 = float(input("Enter your second number: "))




    if choice == "1":
        result = add(num1, num2)

    elif choice == "2":
        result = subtract(num1, num2)


    elif choice == "3":
        result = multiply(num1, num2)

    elif choice == "4":
        result = divide(num1, num2)


    print(f"Result: {result}")


        


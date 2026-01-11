
# calulator

def add(a,b):
    return a+b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Division by zero is not allowed"
    return a / b
while True:
    print("\n------------ Calculator -----------")
    print("1. Addition")
    print("2. Substraction")
    print("3. Multiplication")
    print("4. Divide")
    print("5. exit")

    choice = int(input("enter your  choice : "))

    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    if choice>5 or choice<1:
        print("invalid choice!")
        continue

    if choice == 5:
        print("----> program terminated <----")
        break

    if choice == 1:
        print("Result = ",add(a,b))

    elif choice == 2:
        print("Result =", subtract(a,b))

    elif choice == 3:
        print("Result =", multiply(a,b))
    
    elif choice == 4:
        print("Result =", divide(a,b))
    


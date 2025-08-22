import math

def calculator():
    print("Choose operation: +, -, *, /, %, **, fact")
    op = input("Enter operation: ")

    if op == "fact":
        num = int(input("Enter a number: "))
        print("Result =", math.factorial(num))

    else:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        if op == "+": print("Result =", a + b)
        elif op == "-": print("Result =", a - b)
        elif op == "*": print("Result =", a * b)
        elif op == "/":
            if b == 0:
                print("Error: Cannot divide by zero")
            else:
                print("Result =", a / b)
        elif op == "%": print("Result =", a % b)
        elif op == "**": print("Result =", a ** b)
        else:
            print("Invalid operation")


calculator()

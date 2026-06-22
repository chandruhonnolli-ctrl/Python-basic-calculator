num1 = float(input("Enter first number: "))
Operator = input("Enter Operators: ")
num2 = float(input("Enter second number: "))

if Operator == "+":
    print("Result", num1 + num2)

elif Operator =="-":
    print("Result", num1 - num2)

elif Operator == "*":
    print("Result", num1 * num2)

elif Operator == "/":
    if num2 !=0:
        print("Result", num1 / num2)
    else:
        print("Cannot divided by zero")

else:
    print("Invalid operator")
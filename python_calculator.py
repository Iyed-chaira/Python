import math
operator = input("enter an operator (+,-,*,/): ")
num1 = float(input("Enter the first number : "))
num2 = float(input("Enter the second number : "))

if operator == "+":
    result = num1 + num2
elif operator == "-":
    result = num1 - num2
elif operator == "*":
    result = num1 * num2
elif operator =="/":
    result = num1 / num2
else:
    print("please enter a valid operator ")

print(f"the result is {round(result , 3)}")
#Make a simple calculator
print("Welcome to the simple calculator!")
x = float(input("Please enter the first number: "))
y = float(input("Please enter the second number: "))
operator = input("Enter the operator (+, -, *, /): ")

if operator == "+":
    result = x + y
elif operator == "-":
    result = x - y
elif operator == "*":
    result = x * y
elif operator == "/":
    if y != 0:
        result = x / y
    else:
        result = "Error! Division by zero."
else:
    result = "Invalid operator!"
print("Your result is: ", result)          
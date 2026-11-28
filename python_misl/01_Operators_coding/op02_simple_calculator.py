num1 = input("Enter first number: ")
num2 = input("Enter second number: ")
operation = input ("Enter operation ( + , - , * , / : please enter one of these operations): ")

# for addition
if operation == "+":
    sum = float(num1) + float(num2)
    print(sum)
# for substraction
if operation == "-":
    sub = float(num1) - float(num2)
    print(sub)
# for multiplication
if operation == "*":
    mul = float(num1) * float(num2)
    print(mul)
# for division
elif operation == "/":
    div = float(num1) / float(num2)
    print(div)

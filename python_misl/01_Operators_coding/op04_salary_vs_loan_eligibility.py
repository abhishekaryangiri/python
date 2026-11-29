salary = int(input("Enter your monthly salary:"))
loan = int(input("Enter your loan amout: "))

# loan will be 10X of salary
if salary <= loan * 10:
    print("You are eligible for loan upto: ", salary * 10)
else:
    print("You are not eligible for loan")
price = int(input("Enter price: "))
discount = int(input("Enter dicount in percentage: "))
discount_formula =  (price * discount) / 100
final_price = price - discount_formula
print("Final price after discount is: ", final_price)
product_list = ["Phone", "Laptop", "Books", "pen", "Charger"]
user_input = input("Enter product name: ")

if user_input in product_list:
    print("Product is available: ", user_input)
else:
    print("Product is not available: ", user_input)
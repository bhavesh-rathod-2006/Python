

# Que. 6
#  Create a dictionary of products and prices. Accept a product name from the user and print its price using get(). Show Product not found if it is not available.


products = {
    "Laptop": 55000,
    "Mouse": 500,
    "Keyboard": 1200,
    "Monitor": 12000,
    "Headphones": 2500
}
a = input("Serch product price => ").capitalize()
result = products.get(a, "Product not found")

if a in products:
    print(f"The price of product is => {result}")
else:
    print(result)    
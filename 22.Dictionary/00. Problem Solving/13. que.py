
#  Que. 13
#  Create a dictionary of products and their stock quantities. Use items() to print the products with stock below 10. Then find the total stock using values().


stock = {
    "Laptop": 15,
    "Mouse": 8,
    "Keyboard": 5,
    "Monitor": 12,
    "Headphones": 3
}

lowStock = {}
count = 0
for i,j in stock.items():
    if j < 10 :
        lowStock.update({i:j})

for k in lowStock.values():
    count+=1

print(lowStock)
print(f"The numbers of stock whitch's stock is below 10 => {count}")


# {'Mouse': 8, 'Keyboard': 5, 'Headphones': 3}
# The numbers of stock whitch's stock is below 10 => 3



#  Que. 10
#  Given:

#  Calculate the revenue of each product and the total revenue of all products.


price = {
    "Pen": 10,
    "Notebook": 50,
    "Bag": 700,
    "Bottle": 250
}
quantity_sold = {
    "Pen": 120,
    "Notebook": 45,
    "Bag": 8,
    "Bottle": 20
}

total = {}

for i,j in price.items():
    total.update({i:quantity_sold[i]*j})

print(total)


# {'Pen': 1200, 'Notebook': 2250, 'Bag': 5600, 'Bottle': 5000}
import csv
with open("./product.csv","w",encoding="utf-8")as file:
    write=csv.writer(file)
    products = [["name","price"],["Pen", 10], ["Notebook", 50], ["Pencil", 5]]
    write.writerows(products)

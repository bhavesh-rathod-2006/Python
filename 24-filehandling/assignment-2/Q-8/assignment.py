import csv
search=input("enter what to search:-").lower().strip()
with open("./product.csv","r",newline="")as file:
    reader=csv.DictReader(file)
    for ch in reader:
        if search in ch["name"].lower():
            print(ch["name"]+":"+ch["price"])
        else:
            print("Product not found heere")
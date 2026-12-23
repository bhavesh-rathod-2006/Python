import csv
with open("./demo.csv","r",encoding="utf-8")as file:
    data=csv.DictReader(file)
    for ch in data:
        print(ch["name"],ch["marks"])
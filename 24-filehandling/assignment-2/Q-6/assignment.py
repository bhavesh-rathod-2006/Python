import csv
totoal=0
count=0
with open("./marks.csv","r",newline="")as file:
    reader=csv.DictReader(file)
    for ch in reader:
        
        totoal+=int(ch["marks"])
        count+=1
print(totoal)
print("the average of the number are",totoal/count)

import csv
with open("./employee.csv","a",encoding="utf-8",newline="")as file:
    write=csv.writer(file)
    write.writerow([103,"Amit"])
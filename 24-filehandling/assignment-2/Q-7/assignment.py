import csv
with open("./demo.csv","r",newline="")as file:
    student=csv.DictReader(file)
    with open("./passed.csv","a",newline="")as rsfile:
        write=csv.writer(rsfile)
        write.writerow(["name","marks"])
    for ch in student:
        if int(ch["marks"])>=40:
            with open("./passed.csv","a",newline="")as rsfile:
                write=csv.writer(rsfile)
                write.writerow([ch["name"],ch["marks"]])

total=0
count=0
with open("./marks.txt","r",encoding="utf-8")as file:
    marks=file.read().split()
    for ch in marks:
        print(ch)
        total+=int(ch)
        count+=1
print("Total:",total)
print("Average",total/count)
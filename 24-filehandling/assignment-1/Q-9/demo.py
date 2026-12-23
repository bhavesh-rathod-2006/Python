data=""
with open("./sourse.txt","r",encoding="utf-8") as file:
    data=file.read()
with open("./destination.txt","w",encoding="utf-8") as filenew:
    filenew.write(data)

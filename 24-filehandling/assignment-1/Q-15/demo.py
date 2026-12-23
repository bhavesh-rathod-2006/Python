with open("./diary.txt","r") as fileread:
    data=fileread.read()

with open("./diary.txt","a") as file:
    if data=="":
        file.write("Day 1: Learned Python")
    elif data.endswith("\n"):
        file.write("Day 2: Learned file handling")
    else:
        file.writelines(["\n Day 2: Learned file handling"])
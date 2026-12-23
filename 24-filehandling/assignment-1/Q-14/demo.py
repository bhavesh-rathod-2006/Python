with open("./marks.txt","r",encoding="utf-8") as file:
    lins=file.read().split("\n")
    for i in range(len(lins)):
        marks=int(lins[i].split(" ")[1])
        if (marks)>=40:
            with open("./result.txt","a",encoding="utf-8")as resultt:
                resultt.writelines([lins[i].split(" ")[0], " ", "pass","\n"])
        else:
            with open("./result.txt","a",encoding="utf-8")as resultt:
                resultt.writelines([lins[i].split(" ")[0], " ", "Fail","\n"])
    print(lins)
with open("./row.txt","r",encoding="utf-8")as file:
    lines=file.readlines()
    for ch in lines:
        print(ch)
        if ch.strip()!="":
            with open("./clean.txt","a",encoding="utf-8")as newfile:
                newfile.write(ch)
    
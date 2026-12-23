with open("./number.txt","r",encoding="utf-8")as file:
    datas=file.read().split()
    for num in datas:
        if int(num)%2==0:
            with open("./even.txt","a",encoding="utf-8")as evenfile:
                evenfile.write(num+"\n")
        else:
            with open("./odd.txt","a",encoding="utf-8")as oddfile:
                oddfile.write(num+"\n")
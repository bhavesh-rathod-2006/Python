target="python"
occerances=0
with open("./message.txt","r",encoding="utf-8")as file:
    text=file.read().lower().split()
    print(text)
    occerances=text.count(target)
print(occerances)
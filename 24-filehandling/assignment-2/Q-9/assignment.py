import json
highest=0
with open("./demo.json","r",encoding="utf-8")as file:
    data=json.load(file)
    highest=data[0]["marks"]
    for ch in data:
        if int(ch["marks"])>highest:
            highest=int(ch["marks"])
            print(ch["name"],":",ch["marks"])
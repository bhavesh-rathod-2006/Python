import json
with open("./invoentory.json","r")as file:
    student=json.load(file)
ids=int(input("enter id to chnage"))
quantity=int(input("enter an quantiy thee:-"))
for ch in student:
    print(ch)
    if str(ids) in ch["id"]:
        ch["id"]=ids
        ch["quantity"]=quantity
    else:
        print("Product not found")
with open("./invoentory.json","w")as file:
    json.dump(student,file,indent=4)
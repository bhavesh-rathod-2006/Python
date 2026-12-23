import json
with open("./demo.json","r")as file:
    reader=json.load(file)
print(reader)
print(reader["name"])
print(reader["age"])
print(reader["course"])
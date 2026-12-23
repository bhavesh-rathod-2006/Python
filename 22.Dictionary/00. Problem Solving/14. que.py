

#  Que. 14
#  Write a menu-driven program with these options: search a contact using get(), show all names using keys(), show all contacts using items(), delete all contacts using clear() and exit.


contacts = {
    "Rahul": "9876543210",
    "Aisha": "9876501234",
    "Meena": "9876512345",
    "Amit": "9876523456",
    "Priya": "9876534567"
}

print()
search = input("Search a contact => ").capitalize()
result = contacts.get(search , "Contact not found!")
if search in contacts :
    print(f"Contact is found => {result}")
else:
    print(result)     

print()
print("========================================================")
print()

print("All keys are here...")
for i in contacts.keys():
    print(i)

print()
print("========================================================")
print()

print("All values are here...")


for i,j in contacts.items():
    print(j)

print()
print("========================================================")
print()
contacts.clear()
print(contacts)

print()
print("========================================================")
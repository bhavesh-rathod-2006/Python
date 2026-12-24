
#  1. Add daily sales

#  Read a list of integer sales amounts. Print the total.

amount = input("Enter amounts => ")
b = amount.split()
total = 0 
for i in b:
    total+=int(i)
print(f"Total = {total}")

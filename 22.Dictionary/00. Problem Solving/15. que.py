

#  Que. 15
# Create a menu dictionary of dishes and prices, and an empty order dictionary. Display the menu using items(). Accept dishes and quantities from the user, check each price with get(), print the bill with the grand total and then empty the order using clear().


# menu = {
#     "Pizza": 250,
#     "Burger": 120,
#     "Sandwich": 100,
#     "Pasta": 180,
#     "Dosa": 80
# }

# order = {}


# print("This is our menu")
# for i,j in menu.items():
#     print(f"Dish : {i}  price : {j}")
# print()



menu = {
    "Pizza": 250,
    "Burger": 120,
    "Pasta": 180,
    "Sandwich": 100,
    "Coffee": 90
}
print("Coding Gita Dhaba Menu: 🫠")
print("=========================================")
for i,j in menu.items():
    print(f"Dish : {i} ,  price : {j}")
order = {}
print()
print("Enter What You Want?? ")
print()
dish = input("Enter Dish Name: ").title().split(" ")
quant = (input("Enter Quantity of dishes: ")).split(" ")
order = {}
print()
bill = 0
for i in range(len(dish)):
    if dish[i] in menu:
        order.update({dish[i]:quant[i]})
        total = (menu.get(dish[i]))*int(quant[i])
        bill += total
        print(f" Dish Name : {dish[i]} and total price is {total}")
    else:
        print(f" {dish[i]} is not Available")
print(order)

print(f"Final Bill => {bill}")

order.clear()
print(order)
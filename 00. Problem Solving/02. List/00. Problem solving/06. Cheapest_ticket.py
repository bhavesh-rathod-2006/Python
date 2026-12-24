
#  6. Cheapest ticket

#  Read a list of ticket prices in whole rupees. Print the lowest price and how many tickets have that price.

cheapest = (10)**25
ticket_prices = input("Enter ticket's prices => ")

a = ticket_prices.split()

for i in a :
    if cheapest>int(i):
        cheapest = int(i)

tickets = a.count(str(cheapest))

print(f"Lowest price = {cheapest}")
print(f"Tckets = {tickets}")
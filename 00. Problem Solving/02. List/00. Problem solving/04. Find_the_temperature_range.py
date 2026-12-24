
# 4. Find the temperature range

#  Read a list of integer temperatures. Print the highest and lowest temperatures, then their difference.

temperatures = input("Enter tempertures => ")
a = temperatures.split()
highest = -100
lowest = 100

for i in a :
    if highest < int(i):
        highest = int(i)
    if lowest > int(i):
        lowest = int(i)

difference = highest-lowest

print(f"Highest = {highest}")
print(f"Lowest = {lowest}")
print(f"Difference = {difference}")


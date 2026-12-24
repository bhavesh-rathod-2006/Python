
# 1. Remove repeated numbers

#  Read integers into a set. Print the distinct numbers in ascending order, separated by spaces.

numbers = input("Enter numbers => ")
a = numbers.split()
a = set(a)
print(a)

for i in a:
    print(i)
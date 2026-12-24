
# 3. Count a chosen value

#  Read a list of integers. Read a target integer on the next line. Print how often it appears, or 0 if it is missing.

nums = input("Enter numbers => ")
target = input("Enter your target => ")
a = nums.split()

print("Count =",nums.count(target))

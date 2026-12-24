
#  2. Count even and odd numbers

#  Read a list of integers. Count even and odd values separately. Zero is even.

nums = input("Enter numbers => ")
a = nums.split()
countEven = 0
countOdd = 0
for i in a :
    if int(i)%2==0:
        countEven += 1
    else:
        countOdd += 1
print(f"Even = {countEven}")
print(f"Odd = {countOdd}")            


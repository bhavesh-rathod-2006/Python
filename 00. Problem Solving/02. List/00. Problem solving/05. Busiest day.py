
# 5. Busiest day

#  Read the number of visitors for each day. Print the largest visitor count and the number of days that reached it.

nums = input("Enter numbers of visitors => ")
a = nums.split()
most_visitors = 0
for i in a:
    if int(i)>most_visitors :
        most_visitors = int(i)

days = a.count(str(most_visitors))

print(f"Most visitors = {most_visitors}")
print(f"Days = {days}")

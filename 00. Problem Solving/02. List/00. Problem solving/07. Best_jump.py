
# 7. Best jump

#  Read a list of jump distances in centimetres. Print the longest distance and how many jumps reached it.

jumps = input("Enter jump's distances (cm) => ")
a = jumps.split()
longest_jump = 0
for i in a:
    if longest_jump<int(i):
        longest_jump =int(i)
conut = a.count(str(longest_jump))        

print(f"Longest jump = {longest_jump}")
print(f"Count = {conut}")
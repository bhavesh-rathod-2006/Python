num = int(input("Enter a number => "))
r=0
def reverse(num):
    global r
    d = num%10
    r = r*10+d
    if num<10:
        return
    reverse(num//10)
    return r
print(reverse(num))
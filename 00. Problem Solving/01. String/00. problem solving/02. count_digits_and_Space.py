
#  2. Count digits and spaces

# Read a line of text. Count digits and spaces separately. Count each digit of a number.


word = input("Enter anything.. => ")
countSpace = 0
countDigit = 0
for i in word:
    if ord(i)>=48 and ord(i)<=57:
        countDigit += 1
    elif ord(i)==32:
        countSpace += 1

print(f"No. of Digits => {countDigit}")
print(f"No. of spaces => {countSpace}")



# 6. Check the case of letters

#  Read a product code. Count uppercase and lowercase letters separately. Ignore all other characters.


word = input("Enter a string.. => ")

upperCase = 0
lowerCase = 0

for i in word:
    if i.isupper():
        upperCase+=1
    elif i.islower():
        lowerCase+=1

print(f"Uppercase => {upperCase}")
print(f"LowerCase => {lowerCase}")
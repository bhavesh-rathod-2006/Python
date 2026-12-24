

word = input("Enter any string.. => ").lower()
count = 0

for i in word:
    if i not in "aeiou" and i.isalpha() :
        count+= 1
print(f"No. of vowels => {count}")        

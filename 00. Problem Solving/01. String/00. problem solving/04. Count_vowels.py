
#  4. Count vowels

#  Read a line of text. Count all vowels, including repeated vowels. Ignore non-letter characters.


word = input("Enter any string.. => ").lower()
count = 0

for i in word:
    if i in "aeiou":
        count+= 1
print(f"No. of vowels => {count}")        

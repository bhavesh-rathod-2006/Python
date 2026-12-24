

#  7. Analyse a signboard

#  Read a signboard message. Count vowels and consonants separately. Treat uppercase and lowercase letters alike. Ignore spaces, digits and punctuation.

word = input("Enter any string.. => ").lower()
vowelCount = 0
consonantCount = 0
for i in word:
    if i not in "aeiou" and i.isalpha() :
        consonantCount+= 1
print(f"No. of vowels => {consonantCount}")        

for i in word:
    if i in "aeiou":
        vowelCount+= 1
print(f"No. of vowels => {vowelCount}")        

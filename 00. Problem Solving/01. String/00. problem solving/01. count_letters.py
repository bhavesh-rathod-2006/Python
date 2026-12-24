
#  1. Count letters

#  Read a line of text. Count only the letters. Ignore spaces, digits and punctuation.


word = input("Enter any string.. => ").lower()
count=0
for i in word :
    if ord(i)>=97 and ord(i)<=122 :
        count+=1

print(f"Count of letters is => {count}")


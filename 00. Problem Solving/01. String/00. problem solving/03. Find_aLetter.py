
# 3. Find a letter

#  Read a line of text and then a single letter. Count how many times the letter appears, ignoring case.



word = input("Enter any string.. => ").lower()
target = input("Enter target letter.. => ").lower()
print(f"Count => {word.count(target)}")
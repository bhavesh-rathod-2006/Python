

word = input("Enter a string => ").lower()
target=(input("Enter a target letter => ")).lower()
i=0
counts=0
def counting(word,target):
    global counts,i
    if i==len(word):
        return counts

    if word[i]==target:
        counts+=1
    i+=1
    return counting(word,target)
print(counting(word,target))    
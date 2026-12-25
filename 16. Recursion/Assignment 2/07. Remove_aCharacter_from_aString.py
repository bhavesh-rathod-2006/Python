
word = input("Enter a random string => ").lower()
removal = input("Enter a relumal letter => ").lower()
result = ""

i=0
def rstFunc(word):
    global i,result
    if i == len(word):
        return result

    if word[i]!=removal:
        result += word[i]
    i+=1    
    return rstFunc(word)
print(rstFunc(word))


word = input("Enter a string => ").lower()

i=0
j=len(word)-1
def palindrome(word):
    global i,j
    if i==j or i+1==j :
       return "Palindrome !"

    if word[i]==word[j]:
        i+=1
        j-=1
        return palindrome(word)
    else:
        return "Not Palindrome!"    
print(palindrome(word))    
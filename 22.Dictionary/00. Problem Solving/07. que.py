

#  Que. 7
#  Given fruits = {"Apple": 120, "Banana": 50, "Mango": 90}, accept a fruit name and check it using keys(). Then accept a price and check it using values().


fruits = {
    "Apple": 120,
    "Banana": 50,
    "Mango": 90
}

inputFruits = input("Enter a fruit name => ").capitalize()

if inputFruits in fruits:
    print(inputFruits , "is Available ")
    inputPrice = int(input(f"Enter price of {inputFruits} => "))
    if fruits[inputFruits]==inputPrice:
        print(f"Accepted , the price of {inputFruits} is {inputPrice}")
    else:
        print(f"Not Accepted , the price of {inputFruits} is not {inputPrice}")
else:
    print(inputFruits , "is not Available ")


    

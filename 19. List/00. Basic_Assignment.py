
# Q. 1
#  Create a list of five numbers and print the first and last elements.

# numbers = [ 1 , 2, 3 , 4, 5 ]
# print(numbers[-1])        # 5





#  Que. 2
#  Create a list of five names. Update the second name.

# names = [ "Bhavesh" , "Prakash" , "Pratham" , "Praveen" , "Lakshya" ]
# names[1] = "Dinesh"
# print(names)                           # ['Bhavesh', 'Dinesh', 'Pratham', 'Praveen', 'Lakshya']




# Que. 3
# Traverse a list of numbers using a for loop and print each number.

# numbers = [ 1 , 2, 3 , 4, 5 ]

# for number in numbers:
#     print(number , end=" ")      # 1 2 3 4 5 




#  Que. 4
#  Add an element using append(), insert(), and extend(). Observe the difference.

# numbers = [ 1 , 2, 3 , 4, 5 ]
# numbers.append(6)
# numbers.insert(6,7)
# numbers.extend([8, 9,10])
# print(numbers)





# Que. 5
#  Remove an element using remove() and pop().

# numbers = [ 1 , 2, 3 , 4, 5 ]

# numbers.remove(3)
# print(numbers)      # [1, 2, 4, 5]

# numbers.pop(0)
# print(numbers)       # [2, 4, 5]






#  Que. 6
#  Check whether a given value exists in a list using in.

# numbers = [ 1 , 2, 3 , 4, 5 ]
# print(2 in numbers)        # True
# print(7 in numbers)        # False




#  Que. 7
#  Find the length of a list without manually counting its elements.

# numbers = [ 1 , 2, 3 , 4, 5 , 6 ]

# count = 0 
# for number in numbers:
#     count += 1
# print("Length of list is => " , count)    






#  Que. 8 
#  Given a list of ten numbers, print the first five elements using slicing.

# numbers = [ 1 , 2, 3 , 4, 5 , 6 , 7 , 8 , 9 , 10 ]

# print(numbers[0:5])




# Que. 9
#  Given a list, print every second element using slicing.

# numbers = [ 1 , 2, 3 , 4, 5 , 6 , 7 , 8 , 9 , 10 ]

# print(numbers[0::2])






#  Que. 10
#  Reverse a list using slicing without changing the original list.

# numbers = [ 1 , 2, 3 , 4, 5 , 6 , 7 , 8 , 9 , 10 ]
# print(numbers[::-1])




#  Que. 11
#  Create a nested list containing three rows of three numbers. Print the middle element.

# nums = [ 1 , 2, [ 4 , 6 ,8] ,3 ]
# print(nums[2][1])






#  Que. 12
#  Traverse a 2D list using nested loops and print it in row-and-column format.

# matrix = [
#     [1 , 2, 3],
#     [4 , 5, 6],
#     [7 , 8 , 9 ]
# ]

# for i in range(len(matrix)):
#     for j in range(len(matrix[i])):
#         print(matrix[i][j] , end=" ")
#     print()        





# # Que. 13
# #  Create a 2 × 2 matrix and calculate the sum of all its elements.

# matrix = [
#     [1 , 2, 3],
#     [4 , 5, 6],
#     [7 , 8 , 9 ]
# ]

# sum = 0 
# for i in range(len(matrix)):
#     for j in range(len(matrix[i])):
#         sum += matrix[i][j]
# print("Sum of elements of list => ", sum)        







#  Que. 14
#  Create two 2 × 2 matrices and add them using nested loops.

# matrix = [
#     [1,2],
#     [3,4]
# ]
# sum = 0
# for i in range(len(matrix)):
#     for j in range(len(matrix[i])):
#      sum += matrix[i][j]

# print("Sum of matrix is => " , sum)
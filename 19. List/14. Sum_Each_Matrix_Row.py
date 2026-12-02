

#  Problem statement: Given a 2 × 3 matrix, print the sum of each row on a separate line.

matrix = [
    [ 1 , 2 , 3 ],
    [ 4 , 5 , 6 ]
]

for i in range(len(matrix)):
     sum = 0 
     for j in range( len(matrix[i])):
          sum += matrix[i][j]
     print(sum)     

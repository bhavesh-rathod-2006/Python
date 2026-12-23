

#  Que. 5
#  Store the marks of five subjects in a dictionary. Using values(), find the total, average, highest and lowest marks.

marks = {
    "Maths": 85,
    "Science": 92,
    "English": 78,
    "Computer": 95,
    "Hindi": 88
}

highest = 0
lowest = 100
total=0
for i in marks.values():
    if highest<i:
        highest = i
    if lowest>i:
        lowest=i
    total+= i

average = total/len(marks)

print(f"Highest marks => {highest}")
print(f"Lowest marks => {lowest}")
print(f"total marks => {total}")
print(f"Average is => {average}")


# Highest marks => 95
# Lowest marks => 78
# total marks => 438
# Average is => 87.6


#  Que. 12
#  Using the students dictionary from Q11, find the student with the highest total marks.

students = {
    "Aisha": {"Maths": 85, "Science": 96, "English": 78},
    "Rahul": {"Maths": 62, "Science": 58, "English": 70},
    "Meena": {"Maths": 95, "Science": 92, "English": 98}
}


for i,j in students.items():
    total = 0 
    name = i
    for k,l in j.items():
        total+= l
    highest=0
    if total>highest:
        highest=total
        name = i
print(f"{name} scores higheset total marks and that is => {highest}")        



# Meena scores higheset total marks and that is => 285
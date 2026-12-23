
#  Que. 11
#  Given:

students = {
    "Aisha": {"Maths": 85, "Science": 96, "English": 78},
    "Rahul": {"Maths": 62, "Science": 58, "English": 70},
    "Meena": {"Maths": 95, "Science": 92, "English": 98}
}

# Use items() and values() to print each student's subject marks, total and percentage (each subject is out of 100).

for i,j in students.items():
    total = 0
    print(f"Student Name: {i}")
    for k,l in j.items():
        total+=l
        print(f"marks in {k} => {l} ")

    percentage = total/len(j)    
    print(f"Total Marks => {total}") 
    print(f"Percentage => {percentage}%")   
    print()
    print("=====================================================")
    print()

        


# Student Name: Aisha
# marks in Maths => 85 
# marks in Science => 96 
# marks in English => 78 
# Total Marks => 259
# Percentage => 86.33333333333333%

# =====================================================

# Student Name: Rahul
# marks in Maths => 62 
# marks in Science => 58 
# marks in English => 70 
# Total Marks => 190
# Percentage => 63.333333333333336%

# =====================================================

# Student Name: Meena
# marks in Maths => 95 
# marks in Science => 92 
# marks in English => 98 
# Total Marks => 285
# Percentage => 95.0%

# =====================================================



#  Que. 8
#  Create a dictionary of five employees and their salaries. Use items() to print employees earning more than ₹40,000, and count them.


employees = {
    "Rahul": 35000,
    "Aisha": 45000,
    "Meena": 55000,
    "Amit": 40000,
    "Priya": 60000
}

count = 0

for i,j in employees.items():
    if j > 40000 :
        count+=1
        print(f"{i} earns {j} rupees per month")
print(f"total {count} employees earn more than 40000")        



# Aisha earns 45000 rupees per month
# Meena earns 55000 rupees per month
# Priya earns 60000 rupees per month
# total 3 employees earn more than 40000

#  Que. 2
# Create a dictionary of five countries and their capitals. Use items() and a loop to print each pair as The capital of India is New Delhi.

countries = {
    "India": "New Delhi",
    "USA": "Washington D.C.",
    "Japan": "Tokyo",
    "France": "Paris",
    "Australia": "Canberra"
}

for i,j in countries.items():
    print(f"The Capital of {i} is {j}")

# for i in countries.items():
#     print(f"The capital of {i[0]} is {i[1]}")


# The capital of India is New Delhi
# The capital of USA is Washington D.C.
# The capital of Japan is Tokyo
# The capital of France is Paris
# The capital of Australia is Canberra    
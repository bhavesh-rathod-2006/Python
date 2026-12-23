
#  Que. 9
#  Given numbers = {"a": 11, "b": 24, "c": 37, "d": 48, "e": 50}, use items() to print the keys with even values and the keys with odd values separately.

numbers = {
    "a": 11,
    "b": 24,
    "c": 37,
    "d": 48,
    "e": 50
}

p = {}
q = {}

for i,j in numbers.items():
    if j%2==0:
        p.update({i:j})
    else:
        q.update({i:j})

print(p)       #  {'b': 24, 'd': 48, 'e': 50}
print(q)       #  {'a': 11, 'c': 37}
 


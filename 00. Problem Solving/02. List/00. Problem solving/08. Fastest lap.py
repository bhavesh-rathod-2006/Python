
#  Fastest lap

#  Read a list of lap times in seconds. Print the fastest time and how many laps took that time.


lap_time = input("Enter lap's times => ")
a = lap_time.split()
fastest_lap = (10)**25
for i in a :
    if int(i) < fastest_lap:
        fastest_lap =int(i)
count = a.count(str(fastest_lap))        

print(f"Fastest time = {fastest_lap}")
print(f"Count = {count}")
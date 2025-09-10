import time

my_time = int(input("Enter the time in seconds : "))

for x in range(0 , my_time):
    print(x)
    time.sleep(1)

print("TIME'S UP!")

my_time = int(input("Enter a time : "))
for x in range(my_time, 0 , -1):
    print(x)
    time.sleep(1)
print("TIME'S UP!")


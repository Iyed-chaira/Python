import math

x = 9.
print(math.pi)
print(math.e)
#result = math.sqrt(x)
#result =math.ceil(x)       round up
#result =math.floor(x)      round down



#exercise calculate circumference of circle

radius = float(input("Enter the radius of a circle : "))
circumference = 2 * math.pi * radius 

print(f"the circumferenceis is : {round(circumference , 2)}cm")

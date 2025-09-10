#collection = single "variable" used to store multiple values
# List = [] ordered and changeable , duplicates OK
# Set = {} Unordered and immutable , but Add/Remove OK ,  No Duplicates 
# Tuples ()= ordered and unchangeable , Duplicates OK , Faster

fruits = {"apple" , "orange" , "banana ", "coconut","apple"}

print(fruits)

#print(help(fruits))      so i know the methods of the set
#print(len(fruits))       the lenght
#print("apple" in fruits)  # boolean true or false


print("\n Now the tuples \n")

fruits = ("apple" , "orange" , "banana ", "coconut","apple")

#print(help(fruits))      so i know the methods of the set
#print(len(fruits))       the lenght
#print("apple" in fruits)  # boolean true or false

print(fruits.index("apple"))
print(fruits.count("apple"))

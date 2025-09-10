#collection = single "variable" used to store multiple values
# List = [] ordered and changeable , duplicates OK
# Set = {} Unordered and immutable , but Add/Remove OK ,  No Duplicates 
# Tuples ()= ordered and unchangeable , Duplicates OK , Faster

fruits = ["apple" , "orange" , "banana ", "coconut","apple"]


#print(dir(fruits))
#print(help(fruits))


print(len(fruits))


for fruit in (fruits):
    print(fruit,end=" | \n")
    
fruits[1]

print(fruits)

print("apple" in fruits)  # boolean true or false


# ///////// Now for lists methods 


# fruits.append("pinapple")          append() to add an element to the list 
# fruits.remove("apple")             remove() to remove an element from the list
# fruits.insert(0,"apple")           insert(place , value) to add an element in specific place
# fruits.sort()                      litterally sort the list by order  (names or nums)
# fruits.reverse()                   reverse the list 
# fruits.clear()                     delete all the elements
# print(fruits.index("apple"))       returns the insex of the first occuranceof the element in the list
# print(fruits.count("apple"))       returns number of occurances



#fruits = ["apple", "orange", "banana", "orange"]
#positions = [i for i, val in enumerate(fruits) if val == "orange"]
#print(positions)  # [1, 3]        that's how to look for all occurances

for x in range(len(fruits)):
     print(fruits[x])
     print(x ,"\n")

position = [(i , val) for i , val in enumerate(fruits) if val =="apple"]
print(position)
    
for i, val in enumerate(fruits):
    if val == "orange":
        print(i, val)

print(i)  # ✅ This works
print(val)  # ✅ This works


fruits.clear()
fruits.append()

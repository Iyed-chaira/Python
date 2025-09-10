# dictionary = a collection of {key:value} pairs 
#              ordered and changeable . No duplicates

Capitals = {"USA" : "Washington D.C" ,
            "India" : "New Delhi" ,
            "China": "Beijing" ,
            "Russia": "Moscow"}

#print(dir(Capitals))
#print(help(dir(Capitals)))

print(Capitals.get("USA"))

if Capitals.get("Japan"):
    print("That Capital exists")
else:
    print("That capital doesn't exist")

print("-------------------------------------------------------------------------------")

Capitals.update({"Germany": "Berlin"})         #update can add a new key and and value or 
Capitals.update({"USA":"Detroit"})             # change the value for a key 
Capitals.update({"USA": "Washington D.C"})

#Capitals.pop("China")                           #remove the selected key and it's value
#Capitals.popitem()                              #remove the last key and it's value 
#Capitals.clear()                                #clear the dictionary


keys = Capitals.keys()                          #get only the keys as a list object
print(keys)                                     #get the keys one by one (iterate)

print("-------------------------------------------------------------------------------")

for key in Capitals.keys():                      
    print(key , end= " ")
print()
print("-------------------------------------------------------------------------------")




values = Capitals.values()                     #get only the values as a list object
print(values)
print("-------------------------------------------------------------------------------")
for value in Capitals.values():
    print(value, end= " ")




print("-------------------------------------------------------------------------------")
items = Capitals.items()                        #return a deict obj items =[(),(),()] 
print(items)                                    #Which resemblese 2d list of tuples.
print("-------------------------------------------------------------------------------")
for key , value in Capitals.items():
    print(f"{key} : {value}")



print("-------------------------------------------------------------------------------")
print(Capitals)
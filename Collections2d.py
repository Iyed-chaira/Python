fruits = ["apple", "orange", "banana", "coconut"]
vegetable = ["celery", "carrots" , "potatos"]
meats = ["chicken", "fish", "turkey"]

groceries = [fruits, vegetable, meats]

print("1")
print(groceries[1][2])

print("2")
for collection in groceries:
    print(collection)

print("3")
for collection in groceries:
    for food in collection:
        print(food,end=" ")
    print()    
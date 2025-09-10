foods = []
prices = []
total_price = 0

while True:
    food = input("Enter a food to buy (press q or Q to quit)")
    if food.lower() == "q":
        break
    else:
        price = float(input(f"Enter the price of the {food}: $"))  
        foods.append(food)
        prices.append(price)

for food,price in zip(foods,prices):
    print(f"you ordered {food} prices as {price}")
    
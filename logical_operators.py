temp = 20
is_raining = True
if temp > 35 or temp < 0 or is_raining :
    print("The outdoor event is canceled  ")
else:
    print("the outdoor event is still schedueled ")


is_sunny = True

if temp >= 28 and is_sunny:
    print("it is HOT outside 🥵")
    print("it is SUNNY 🌞")
elif temp<= 0 and is_sunny:
    print("it is cold outside 🥶")
    print("it is Sunny 🌞")
elif 28 > temp > 0 and is_sunny:
    print("it is warm outside 🙂")
    print("it is Sunny 🌞")
elif temp >= 28 and not is_sunny:
    print("it is HOT outside 🥵")
    print("it is cloudy ☁")
elif temp<= 0 and not is_sunny:
    print("it is cold outside 🥶")
    print("it is cloudy ☁")
elif 28 > temp > 0 and not is_sunny:
    print("it is warm outside 🙂")
    print("it is cloudy ☁")
    
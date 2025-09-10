age = int(input("enter your age : "))

if age >=100:
    print("you are dead")
elif age <=0 :
    print("youhaven't been born yet")
elif age >= 18 :
    print("you are now signed up")
else:    
    print("you must be +18 to sign up")


#exercise 1 
name = input("enter your name : ")
if name == "" :
    print("dude enter your name")
else:
    print(f"your name is {name}")
    

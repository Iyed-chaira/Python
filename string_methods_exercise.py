username = input("Enter a username :")

if len(username) > 12 : 
    print("Your username should be less than 12 charecters ")
elif not username.find(" ") == -1:
    print("Your username should have not have any spaces ")
elif not username.isalpha():
    print ("your username should not have any digits ")
else:
    print(f"Welcome {username}")

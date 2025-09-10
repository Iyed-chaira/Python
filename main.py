if 5>2:
    print("five is greater than two!")
x = 4
print(type(x))


#python unpacking a list or a tuple 
fruits=["apple","orange","banana"]
a,b,c = fruits
print(a , b , c )
print(a +" "+ b + c)

# now talking about global vars 

y = "iyad"
z ="mohamed"

def func():
    y = "chaira"
    print("y in the local is "+ y)
    #now we can change the global variable z inside our function 
    #if we didn't do that we just gonna create a local variable with the same name as the global one 
    global z
    print("z = "+z)
    z = "IWCarry"
    
func()

print ("new z is "+z)
print("while y is still "+y) 


f =float(5)

print("f is",type(f))

print(f"my number is {f}") # this is kinda similair to c 



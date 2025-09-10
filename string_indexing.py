#the formula is [start : end : step]

credit_number ="1234-5678-9012-3456"

print(credit_number[1])
print(credit_number[0:4])#or print(credit_number[:4])        : from 0 to 3

print(credit_number[5:]) # from 5 to the end
print(credit_number[-1]) # starting from the end 

print(credit_number[::2])#starting from the beginning every 2 steps 

last_digits = credit_number[-4:]

print(last_digits)

#reversing the string 

credit_number2 = credit_number[::-1] 
print(credit_number2)

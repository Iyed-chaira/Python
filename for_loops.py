#Formula for x in range (start , end , step)

for x in range(0 , 5):
    print(f"{x}IWcarry is the best adc ever ")

for x in reversed(range(0 , 10)):
    print(f"{x}IWCarry is the best jg ever ")

for x in range(0 , 4 , 2):
    print(f"{x}IWCarry is the best mid ever")

for x in range(0 , 10 , 2):
    if x == 4:
        continue
    elif x==8:
        break
    else:
        print(f"{x}IWCarry is the best support ever")
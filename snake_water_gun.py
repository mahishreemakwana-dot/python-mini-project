import random 
user=int(input("""enter 0 for snakeA
        enter 1 for water 
        enter 2 for gun: """))
comp=random.randint(0,2)
print("computer choose:", comp)
if user==comp:
    print("match draw")
elif (user==0 and comp==1) or (user==1 and comp==2) or (user==2 and comp==0):
    print("user wins")
elif user in [0, 1, 2]:
    print("computer wins")
else:
    print("invalid input")

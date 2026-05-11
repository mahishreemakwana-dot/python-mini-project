#Create a console animation, Randomly move text left and right,
# Display “Happy Birthday” and symbols repeatedly
#importing time module to use time delay:pause of program before it contineous
import time
from random import randint

for x in range(10):
    j=randint(1, 4)
    i=randint(1, 80)
    print("\n"*j)
    print(" "*i, "\U0001F382 happy birthday \U0001F388")
    print("\n"*j)
    time.sleep(1)


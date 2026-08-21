import time
import random

ch="ABCDEFGHIJKLMNOPQRSTUVWXYZ"

pw=input("Set password: ")

print("Password set successfully!")
print("\nAccessing data...\n")

geuss=""

while geuss!=pw:
    geuss=""
    for letter in range(len(pw)):
        geuss+=random.choice(ch)
    print(geuss)
    time.sleep(0.1)


print("\nPassword found: "+geuss)


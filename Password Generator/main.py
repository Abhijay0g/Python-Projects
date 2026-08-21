import random
import string
import time
import colorama

colorama.init()
text = "Welcome to secure " + colorama.Fore.GREEN + "Password Generator" + colorama.Style.RESET_ALL

for char in text:
    print(char, end="", flush=True)
    time.sleep(0.02)  
print()


pw_length= int(input("Enter the Password length:"))
case=str(input("Enter the type of case you want(upper,lower,random)\n"))
pw=''.join(random.choice(string.ascii_letters(random.randint))for _ in range (pw_length))
f=case.lower()
if f =="upper":
    print(pw.upper())
elif f=="lower":
    print(pw.lower())
else:
    print(pw)



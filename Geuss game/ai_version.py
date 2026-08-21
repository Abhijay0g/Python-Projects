import random
from colorama import Fore, Style

def generate_random_number():
    return random.randint(1, 100)

num = generate_random_number()
attempts = 0

while True:
    guess = int(input("Guess the number between 1 and 100: "))
    attempts += 1

    if guess < num:
        print("Too low! Try again.")
    elif guess > num:
        print("Too high! Try again.")
    else:
        print(Style.BRIGHT + Fore.GREEN + "You won a brand new second hand car!")
        print(Fore.CYAN + f"You guessed it in {attempts} attempts.")
        break
print(Style.RESET_ALL )
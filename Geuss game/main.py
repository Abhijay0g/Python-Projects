import random

def generate_random_number():
    return random.randint(1,100)


num=generate_random_number()

geuss=int(input("Guess the number between 1 and 100: "))


if geuss<num:
    print("Too low! Try again.")
elif geuss>num:
    print("Too high! Try again.")
else:
    print("You won a brand new second hand car!")

print(f"The number was:{num}")


    
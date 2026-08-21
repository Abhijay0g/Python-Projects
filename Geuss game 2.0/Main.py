import random



def random_number():
   
    difficulty = input("Choose a difficulty level (easy(1-100), medium(1-500), hard(1-1000)): ").lower()
    while difficulty not in ["easy", "medium", "hard"]:
        print("Invalid difficulty level. Please choose 'easy', 'medium', or 'hard'.")
        difficulty = input("Choose a difficulty level (easy(1-100), medium(1-500), hard(1-1000)): ").lower()
    if difficulty == "easy":
        return random.randint(1, 100)
    elif difficulty == "medium":
        return random.randint(1, 500)
    elif difficulty == "hard":
        return random.randint(1, 1000)
    
    

secret_number = random_number()

def guess_number():
    attempts = 0
    while True:
        tukka = int(input("Guess a Number;\n "))
        attempts += 1
        if tukka < secret_number:
            print("Too low! Try again.")
            print(f"You have made {attempts} attempts.")
        elif tukka > secret_number:
            print("Too high! Try again.")
            print(f"You have made {attempts} attempts.")
        else:
            print(f"Congratulations! You've guessed the number {secret_number}.")
            print(f"You have made {attempts} attempts.")
            break

guess_number()
import random


Words=[
    "apple", "mountain", "river", "galaxy", "keyboard", "lantern", "bicycle", "thunder", "crystal", "forest", "blanket", "window", "rocket", "sunrise", "notebook", "cactus", "chocolate", "diamond", "airplane", "pillow", "pumpkin", "library", "rainbow", "suitcase", "guitar", "volcano", "elephant", "compass", "pirate", "candle", "telescope", "hurricane", "sandwich", "castle", "squirrel", "popcorn", "necklace", "tornado", "butterfly", "calendar", "backpack", "violin", "desert", "penguin", "umbrella", "treasure", "spaceship", "coconut", "lighthouse", "dragon", "coffee", "sunflower", "magnet", "pancake", "camera", "bridge", "feather", "jellyfish", "glacier", "helmet", "strawberry", "octopus", "microscope", "moonlight", "fireplace", "hammer", "snowflake", "astronaut", "painting", "pineapple", "cinnamon", "skateboard", "waterfall", "anchor", "acorn", "bamboo", "comet", "coral", "eclipse", "falcon", "fossil", "harbor", "igloo", "jungle", "koala", "marble", "oasis", "orchid", "pebble", "quartz", "reef", "safari", "temple", "unicorn", "valley", "whistle", "yacht", "zipper", "emerald", "breeze", "chimney", "dolphin", "meadow"
]


# --------------------------------
#    Choosing a Secret Word
# --------------------------------

def secret_word():
    return random.choice(Words)


# --------------------------------
#   Displaying the Secret Word
# --------------------------------

def display_word(secret, guessed):

    for letter in secret:

        if letter in guessed:
            print(letter, end=" ")

        else:
            print("_", end=" ")


    print()

# -------------------------------
#   Check if player has guessed
#           every letter
# -------------------------------


def tukka_op(secret, guessed):
    for letter in secret:

        if letter not in guessed:
            return False
        
    return True


# --------------------------------
#           Main Game
# --------------------------------

def play_game():
    secret = secret_word()

    geuessed = []

    Lives = 6

    print("======HangMan=======")

    while Lives > 0:
        draw_hangman(Lives)
        print("\nLives:",Lives)

        print("guessed letters:", geuessed)

        display_word(secret, geuessed)

        geuss= input("Geuss a Letter:").lower()

        if len(geuss) != 1:
            print("Please enter a letter.")
            
            continue
        elif geuss == secret:
            print("\nCongratulations! You guessed the word:", secret)
            return
            


        #Allreday guessed letter
        if geuss in geuessed:
            
            print("You have already guessed that letter.")
            continue

        geuessed.append (geuss)

        if geuss in secret:
            print("Good guess!")

        else:
            print("Wrong guess!")
            Lives -= 1 

        

        if tukka_op(secret, geuessed):
            print("\nCongratulations! You guessed the word:", secret)

            
            return
    print("Game Over!")

    print("The word was:", secret)



def draw_hangman(lives):

    stages = [

        r"""
 +---+
 |   |
 O   |
/|\  |
/ \  |
     |
=========
""",

        r"""
 +---+
 |   |
 O   |
/|\  |
/    |
     |
=========
""",

        r"""
 +---+
 |   |
 O   |
/|\  |
     |
     |
=========
""",

        r"""
 +---+
 |   |
 O   |
/|   |
     |
     |
=========
""",

        r"""
 +---+
 |   |
 O   |
 |   |
     |
     |
=========
""",

        r"""
 +---+
 |   |
 O   |
     |
     |
     |
=========
""",

        r"""
 +---+
 |   |
     |
     |
     |
     |
=========
"""
    ]

    print(stages[lives])

# --------------------       
#     Play again
# --------------------

while True:
    play_game()
    play_again = input("\nDo you want to play again? (y/n): ").lower()
    if play_again != "y":
        break






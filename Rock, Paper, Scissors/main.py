import random

while True:

    option=['Rock', "Paper", "Scissors"]

    aa=random.choice(option)

    user_input=str(input("Rock, Paper or Scissors!!!!(R for Rock, p for Paper, s for Scissors):\n"))

    s=user_input.lower()
    bb=(aa+" "+s)


    if bb=="Rock r":
        print ("Draw")
        print(f"computer input:{aa}")


    elif bb == "Paper p":
        print ("Draw")
        print(f"computer input:{aa}")


    elif bb == "Scissors s":
        print ("Draw")
        print(f"computer input:{aa}")


    elif bb == "Rock p":
        print ("You win")
        print(f"computer input:{aa}")


    elif bb == "Paper r":
        print ("You lost")
        print(f"computer input:{aa}")

    elif bb == "Paper s":
        print ("You Win")
        print(f"computer input:{aa}")

    elif bb == "Scissors r":
        print ("You Win")
        print(f"computer input:{aa}")

    elif bb == "Scissors p":
        print ("You Lost")
        print(f"computer input:{aa}")

    elif bb == "Rock s":
        print ("You Lost")
        print(f"computer input:{aa}")

    else :
            print("Invalid Input")


    again=input("Play Again (y/n):\n")
    if again.lower() != 'y':
        break




# rock<paper
# paper<sissors
# sissors<rock
# paper>rock
# sissors>paper
# rock>sissors
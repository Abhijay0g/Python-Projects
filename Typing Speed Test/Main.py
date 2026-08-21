
import random
import time
from colorama import Fore, Style

while True:

    sentences=[
        'The quick brown fox jumps over the lazy dog.',
        'The five boxing wizards jump quickly.',
        'The rhythmic sound of the pouring rain against the window helped him drift off to sleep.',
        'Sphinx of black quartz, judge my vow',
        'Pack my box with five dozen liquor jugs.',

    ]

    sentence= random.choice(sentences)

    print(Fore.LIGHTYELLOW_EX + sentence)
    start_time= time.perf_counter()

    typed_text=input(Fore.BLUE+"Type here.....\n")

    end_time = time.perf_counter()

    mean_time = end_time - start_time


    if sentence == typed_text:
        print(Fore.GREEN + "You Got Every Word Right!!")
    else:
        print(Fore.RED + "Some mistakes were made.")

    print(Fore.MAGENTA + f"You took {mean_time} seconds to complete ")
    words_list= typed_text.split()
    words=len(words_list)
    per_word= mean_time / words
    print(f"You took {per_word} second per word.")
    
    again=input(Fore.LIGHTRED_EX + "Play Again (y/n):\n")
    if again.lower() != 'y':
        break


    
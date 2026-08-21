import time
import sys
import colorama

# This will print the RGB values for black
print(colorama.Fore.RED + "Lyrics of 'Impostor Syndrome' Song by Sidney Gish ‧ 2017\n" + colorama.Style.RESET_ALL)

def type_lyric(line, char_delay=0.075):
    for char in line:
        print(char, end="", flush=True)
        time.sleep(char_delay)
    print()

def print_lyrics():
    lyrics = [
        colorama.Fore.BLUE + colorama.Style.BRIGHT +
        "Just watch me, moving far away ",
        "Nobody even knows my name and",
        "No one suspects that I'm not fine, and",
        "Nobody outs behavioral Frankenstein'",
        "Just look at Victor in L.A",
        r"And Syd with the \"y\" at U of A",
        "And all the majors at the labels",
        "Rebooting soon as I am able\n",
        "Every other day I'm wondering",
        "What's a human being gotta be like?",
        "What's a way to just be competent?",
        "These sweet instincts ruin my life",
        "Every other day I'm wondering",
        "Was it a mistake to try and define",
        "What I'm certain's mad incompetence?",
        "These sweet instincts ruin my life",

    ]

    delays = [1.8, 1.4, 1.28, 2.35, 1.05, 1.7, 1.68, 2.0, 1.8, 1.6, 1.65, 2.1, 1.8, 1.7, 1.8, 2.3]

    time.sleep(1.5)

    for i, line in enumerate(lyrics):
        type_lyric(line)
        time.sleep(delays[i])

print_lyrics()
import time
import sys

print("Lyrics of 'I Saw Your Face Today' by She & Him ‧ 2008\n")

def type_lyric(line, char_delay=0.065):
    for char in line:
        print(char, end="", flush=True)
        time.sleep(char_delay)
    print()

def print_lyrics():
    lyrics = [
        "I thought I saw your face today",
        "But I just turned my head away",
        "Your face against the trees ",
        "But I just see the memories as they come",
        "As they come",
        "And I couldn't help but fall in love again",
        "No, I couldn't help but fall in love again",
        "I saw it glitter as I grew",
        "And loved it, boy, I never knew",
        "I thought this place was heaven sent",
        "But now it's just a monument in my mind",
        "In my mind",

    ]

    delays = [2.0, 1.7, 1.3, 2.1, 0.8, 1.5, 1.9, 1.6, 1.8, 2.0, 0.9, 1.0]

    time.sleep(1.5)

    for i, line in enumerate(lyrics):
        type_lyric(line)
        time.sleep(delays[i])

print_lyrics()
import time
import sys
import colorama


print(colorama.Fore.RED + "Lyrics of 'Barsaat' Song by Banjaare ‧ 2026\n" + colorama.Style.RESET_ALL)

def type_lyric(line, char_delay=0.07):
    for char in line:
        print(char, end="", flush=True)
        time.sleep(char_delay)
    print()

def print_lyrics():
    lyrics = [
        colorama.Fore.BLUE + colorama.Style.BRIGHT +
        "Chhod ke nai chaal padya tu ",
        "Tod ke nai chaal padya tu",
        "Ban kaali raat chhaavegi",
        "Tanne meri yaad aavegi\n",
        "Ke pyaar isa milna nahi",
        "Kaun mere jisa chaavegi",
        "Chhod ke nai chaal padya tu",
        "Tanne meri yaad aavegi\n",
        "Ke tanne meri yaad aavegi",
        "Tanne meri yaad aavegi",
        "Chhod ke nai chaal padya tu",
        "Tanne meri yaad aavegi\n",
        "....................",#[Instrumental Break]
       
    ]

    delays = [1.7, 1.25, 1.28, 2.35, 1.05, 1.7, 1.68, 2.0, 1.8, 1.6, 1.65, 2.1, 2.00, 3.0]

    time.sleep(1.5)

    for i, line in enumerate(lyrics):
        type_lyric(line)
        time.sleep(delays[i])

print_lyrics()
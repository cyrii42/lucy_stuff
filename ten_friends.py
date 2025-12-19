'''
A quiz about stuff that someone from preschool-to-kindergarten would know.
'''

import random
import os
import time
from collections import deque

from rich import print

recent_prompts = deque([], maxlen=3)

while True:
    os.system("clear")
    x = random.choice([x for x in range(1, 10) if x not in recent_prompts])
    recent_prompts.append(x)
    
    y = 10 - x
    while True:
        answer = input(f"Whose ten friend is {x}?  ")
        answer = answer.replace(",", "")
        if answer.upper() == 'QUIT':
            exit()
        try:
            if int(answer) == y:
                print(":red_heart-emoji:  Correct! :red_heart-emoji:")
                time.sleep(2)
                break
            else:
                print(":cross_mark-emoji: Try again... :cross_mark-emoji:")
                print()
        except ValueError:
            print(f"Invalid input: \"{answer}\".  Try again...")
            print()
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import secrets
import random
import time
import sys
import os

LEET = {
    'a': ['4','@'],
    'b': ['8','6'],
    'e': ['3'],
    'i': ['1','!'],
    'l': ['1','|'],
    'o': ['0'],
    's': ['5','$'],
    't': ['7']
}

SYMBOLS = ['!','@','#','$','%','^','&','*','?','-','_']

ASCII = r"""
  ____                                                 
 / __ \  _ __    __ _  ___  ___   __ _   ___  _ __  
| |  | || '_ \  / _` |/ __|/ __| / _` | / _ \| '_ \ 
| |__| || |_) || (_| |\__ \\__ \| (_| ||  __/| | | |
 \___\_\| .__/  \__,_||___/|___/ \__, | \___||_| |_|
        | |                       __/ |              
        |_|                      |___/               
"""

def basic_variations(word):
    return [
        word,
        word.lower(),
        word.upper(),
        word.capitalize(),
        ''.join(ch.upper() if i%2==0 else ch.lower() for i,ch in enumerate(word))
    ]

def leet_one_random(word):
    out = []
    for ch in word:
        low = ch.lower()
        if low in LEET and secrets.choice([True, False, False]):
            out.append(secrets.choice(LEET[low]))
        else:
            out.append(ch)
    return ''.join(out)

def attach_small_suffix_prefix(s):
    choice_type = secrets.choice(['suffix_num','prefix_num','suffix_sym','prefix_sym','none'])
    if choice_type == 'suffix_num':
        return s + str(secrets.randbelow(1000))
    if choice_type == 'prefix_num':
        return str(secrets.randbelow(1000)) + s
    if choice_type == 'suffix_sym':
        return s + secrets.choice(SYMBOLS)
    if choice_type == 'prefix_sym':
        return secrets.choice(SYMBOLS) + s
    return s

def combine_two(a, b):
    if secrets.choice([True, False]):
        return a + b
    return a + '-' + b

def generate_one(words):
    if len(words) == 0:
        return ''
    if len(words) == 1 or secrets.choice([True, True, False]):
        w = secrets.choice(words)
        strat = secrets.choice(['basic','leet','mixed'])
        if strat == 'basic':
            p = secrets.choice(basic_variations(w))
        elif strat == 'leet':
            p = leet_one_random(w)
        else:
            p = leet_one_random(secrets.choice(basic_variations(w)))
        p = attach_small_suffix_prefix(p)
        if len(p) <= 6 and secrets.choice([False, True, False]):
            p = ''.join(random.sample(p, len(p)))
        return p
    else:
        a = secrets.choice(words)
        b = secrets.choice([x for x in words if x != a] or words)
        va = secrets.choice(basic_variations(a))
        vb = secrets.choice(basic_variations(b))
        combined = combine_two(va, vb)
        return attach_small_suffix_prefix(combined)

def clear_console():
    os.system('cls' if os.name == 'nt' else 'clear')

def main():
    clear_console()
    print(ASCII)
    print("Ø§ÙØªØ¨ ÙÙÙØ§ØªÙ ÙÙØµÙÙØ© Ø¨ÙØ³Ø§ÙØ© (ÙØ«Ø§Ù: Q1 Rachid 123).")
    txt = input(">> ").strip()
    if not txt:
        print("ÙØ§ ÙØªØ¨Øª Ø´Ù. Ø·ÙØ¹ÙØ§.")
        return
    words = txt.split()

    save = input("ØªØ­Ø¨ ØªØ­ÙØ¸ Ø§ÙØ¨Ø§Ø³ÙÙØ±Ø¯Ø§Øª ÙÙ ÙÙÙØ (y/N): ").strip().lower()
    save_file = (save == 'y')

    filename = None
    fh = None
    try:
        if save_file:
            filename = input("Ø§ÙØªØ¨ Ø§Ø³Ù Ø§ÙÙÙÙ ÙØ­ÙØ¸ Ø§ÙØ¨Ø§Ø³ÙÙØ±Ø¯Ø§Øª (ÙØ«Ø§Ù: mycodes.txt): ").strip()
            if not filename:
                print("ÙØ§ Ø§Ø®ØªØ±Øª Ø§Ø³Ù ÙÙÙ. Ø¥ÙØºØ§Ø¡ Ø§ÙØ­ÙØ¸.")
                save_file = False
            else:
                fh = open(filename, 'a', encoding='utf-8')
                print(f"Ø±Ø§Ø­ ÙØªÙ Ø§ÙØ­ÙØ¸ ÙÙ Ø§ÙÙÙÙ: {filename}")

        print("\nØ§Ø¨Ø¯Ø£ Ø§ÙØªÙÙÙØ¯... Ø§Ø¶ØºØ· Ctrl+C Ø¹ÙØ´Ø§Ù ØªÙÙÙ.\n")
        while True:
            pw = generate_one(words)
            ts = time.strftime("%Y-%m-%d %H:%M:%S")
            print(f"{ts}  {pw}")
            if fh:
                fh.write(pw + "\n")
                fh.flush()
            time.sleep(0.15)
    except KeyboardInterrupt:
        print("\nØªÙÙÙØª Ø§ÙØªÙÙÙØ¯ â ØªÙ Ø§ÙØ¥ÙÙØ§Ø¡ Ø¨Ø£Ø¯Ø¨. ØªØ¨Ø§ ØªØ´ÙÙÙ Ø¨Ø¹Ø¯ÙÙ!")
    except Exception as e:
        print("\nØµØ§Ø± Ø®Ø·Ø£:", e, file=sys.stderr)
    finally:
        if fh:
            fh.close()
    print("\n-- Qpassgen -- Ø§ÙØªÙÙ Ø§ÙØªØ´ØºÙÙ. Ø¨Ø§ÙØ¹Ù! --")

if __name__ == "__main__":
    main()

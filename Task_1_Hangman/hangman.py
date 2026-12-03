from __future__ import annotations
import random
import os
import sys

# fallback words if words.txt isn't there
WORDS = [
    "python", "hangman", "terminal", "giraffe", "keyboard",
    "mountain", "elephant", "computer", "sandwich", "umbrella",
    "lighthouse", "chocolate", "adventure", "javascript", "developer",
    "algorithm", "backpack", "dolphin", "festival", "notebook",
    "puzzle", "rocket", "strawberry", "treasure", "violin",
    "wizard", "yogurt", "zeppelin", "bicycle", "cactus",
]

MAX_WRONG = 6
LETTERS = "abcdefghijklmnopqrstuvwxyz"

# gallows - index is how many wrong guesses you have
PICS = [
    r"""
     +---+
     |   |
         |
         |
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
    /|   |
         |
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
    / \  |
         |
    =========
    """,
]


def get_words():
    # try to read words.txt, otherwise use the list above
    try:
        with open("words.txt", "r") as f:
            words = [line.strip().lower() for line in f if line.strip()]
        if words:
            return words
    except FileNotFoundError:
        pass
    return WORDS


def clear():
    # windows uses cls, everything else uses clear
    if os.name == "nt":
        os.system("cls")
    else:
        os.system("clear")


def show(secret, guessed, wrong):
    print(PICS[wrong])
    print("Mistakes:", wrong, "/", MAX_WRONG)
    print("Word:    ", end=" ")
    for letter in secret:
        if letter in guessed:
            print(letter.upper(), end=" ")
        else:
            print("_", end=" ")
    print()
    print("Guessed: ", " ".join(sorted(guessed)) if guessed else "-")
    print("-" * 40)


def ask(guessed):
    # keep asking until the user gives a valid new letter
    while True:
        try:
            ch = input("Guess a letter: ").lower().strip()
        except (EOFError, KeyboardInterrupt):
            print("\nBye!")
            sys.exit()

        if len(ch) != 1:
            print("One letter at a time please.")
        elif ch not in LETTERS:
            print("Letters only, no numbers or symbols.")
        elif ch in guessed:
            print("You already tried", ch.upper(), "- pick another.")
        else:
            return ch


def play():
    secret = random.choice(get_words())
    guessed = set()
    wrong = 0

    clear()
    print("HANGMAN")
    print("You get", MAX_WRONG, "wrong guesses. Good luck.")
    print()

    # keep going while we still have lives and letters left to find
    while wrong < MAX_WRONG and not all(c in guessed for c in secret):
        show(secret, guessed, wrong)
        ch = ask(guessed)
        guessed.add(ch)

        if ch in secret:
            print("Yep,", ch.upper(), "is in the word.")
        else:
            wrong += 1
            print("Nope,", ch.upper(), "is not there.", MAX_WRONG - wrong, "left.")

    clear()
    show(secret, guessed, wrong)
    if all(c in guessed for c in secret):
        print("You won! The word was", secret.upper())
    else:
        print("Game over. The word was", secret.upper())


def main():
    while True:
        play()
        try:
            again = input("\nAgain? (y/n): ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            break
        if again not in ("y", "yes"):
            print("Thanks for playing.")
            break


main()

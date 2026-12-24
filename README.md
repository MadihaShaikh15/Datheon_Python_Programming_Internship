# Datheon Python Programming Internship

Python projects completed during my Python Programming Internship at Datheon. All three run in the terminal and need only Python 3 and its standard library.

## Projects

| Folder | Project | Datheon task |
|---|---|---|
| `Task_1_Hangman/` | Hangman Game | Task 1 |
| `Task_2_File_Organizer/` | File Organizer and Cleanup Utility | Task 3 |
| `Task_3_Chatbot/` | Rule-Based Chatbot | Task 4 |

### Hangman Game
A word-guessing game.

- 6 wrong guesses allowed, with ASCII gallows art
- Rejects repeated, multi-letter and non-letter input
- Reads words from `words.txt` if present, otherwise uses a built-in list
- Option to play again

### File Organizer and Cleanup Utility
Sorts the files in a folder into category subfolders.

- Categories: `Documents`, `Images`, `Videos`, `Archives`, `Code`
- Leaves unknown file types and existing subfolders untouched
- Renames duplicates (`name_1`, `name_2`) instead of overwriting
- Handles permission and file errors, then prints a summary

**Caution:** this moves real files. Try it on a test folder first. Pressing Enter without a path organises the current folder.

### Rule-Based Chatbot
A terminal assistant that answers FAQs.

- Loads greetings and FAQs from `sample_faq.json`, with built-in fallback data
- Matches questions using keywords, regular expressions and word overlap
- Answers more than one topic in a single question
- Shows a list of supported topics for unknown input
- Exits on `bye`, `exit`, `quit` or `goodbye`

FAQ answers are sample data for demonstration.

## How to Run

    git clone https://github.com/MadihaShaikh15/Datheon_Python_Programming_Internship.git
    cd Datheon_Python_Programming_Internship

Then run one project from inside its own folder, so it can find its data files:

    cd Task_1_Hangman
    python hangman.py

    cd Task_2_File_Organizer
    python organizer.py path/to/test_folder

    cd Task_3_Chatbot
    python chatbot.py

## Tech Stack
Python 3: `random`, `os`, `sys`, `shutil`, `pathlib`, `json`, `re`

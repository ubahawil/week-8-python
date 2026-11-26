# Personal Mini-Toolkit

## What It Does
The Personal Mini-Toolkit is a menu-driven Python program that brings together variables, user input/output, conditionals, loops, lists, and f-strings. It offers three tools—a To-Do List (add, view, and clear tasks while the program runs), a Pass / Fail Checker (evaluates scores against a passing threshold), and a Countdown Timer (counts down from a starting number)—inside a loop that returns to the menu until you choose Quit.

## How to Run It
1. Make sure Python 3 is installed on your computer (or open `toolkit.py` in a Python runner/IDE).
2. Open a terminal or command prompt in the folder containing `toolkit.py`.
3. Run `python toolkit.py` (or `python3 toolkit.py`).
4. Type `1`, `2`, `3`, or `4` when prompted to use a tool or quit.

## Reflection
Planning the menu structure and making sure every tool connected cleanly back to the main loop was the hardest part at the start. Getting the To-Do List to keep changes across menu turns while also handling empty input and non-number entries without crashing took the longest to get right. I had to make sure `tasks` was created once in `main()` rather than reset inside the tool function, and wrap number inputs in `try`/`except` blocks so typing letters would not crash the program. Invalid menu choices also needed clear feedback so the user knew why the menu repeated. With one more week, I would add a fourth tool—such as a simple calculator or note saver—and save the to-do list to a text file so tasks stay even after quitting.

# CodeRoaster

#### Video URL: https://youtu.be/bA3Vv5xMHFU

## Description

CodeRoaster is my final project for **CS50’s Introduction to Programming with Python (CS50P)**.

I wanted to make something simple but fun: a small Python program that looks at a line of code and gives you a sarcastic roast based on what it finds.

The idea is basically a **passive-aggressive code reviewer**. It checks for a few common beginner habits, such as using very long lines, using `eval()`, or giving variables names like `x` or `temp`, and then responds with a humorous comment.

The program also uses **ASCII art and text-to-speech**, so the roast isn't just printed on the screen—it is also displayed as a talking cow and spoken aloud.

## How It Works

The program takes the user's input and sends it through three main functions:

1. **`clean_code(text)`**
   Cleans up the user's input by removing unnecessary spaces at the beginning and end. If nothing is entered, it safely returns an empty string.

2. **`analyze_code(line)`**
   Looks at the cleaned line and checks it against a few simple rules:

   * Empty input → `empty`
   * More than 50 characters → `too_long`
   * Contains `eval()` → `dangerous`
   * Contains `x` or `temp` → `lazy_naming`
   * Anything else → `boring`

3. **`generate_roast(roast_types)`**
   Takes the issue found by `analyze_code()` and picks an appropriate roast from a dictionary. The roast is then displayed using the `cowsay` library and spoken using `pyttsx3`.

The program is intentionally simple. It isn't meant to replace a real Python linter. The main goal was to practice breaking a program into functions, working with strings and dictionaries, handling user input, using external libraries, and writing tests with `pytest`.

## File Structure

* **`project.py`** — Contains the main program and the three main functions: `clean_code()`, `analyze_code()`, and `generate_roast()`.
* **`test_project.py`** — Contains `pytest` tests for the functions in `project.py`.
* **`requirements.txt`** — Lists the external libraries needed to run the project.
* **`README.md`** — Contains information about the project and how to use it.

## Dependencies

The project uses two external Python packages:

* **`cowsay`** — Displays the roast as ASCII art.
* **`pyttsx3`** — Converts the roast into spoken audio.

Overall, CodeRoaster was built as a small, practical project to bring together the Python concepts I learned throughout CS50P while also making the final result a little more entertaining.

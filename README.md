# Random Password Generator

A command-line tool that generates strong, random passwords. Built for **Project 3** of the DecodeLabs Python Programming

## Features

- Asks the user for a password length (8-128 characters)
- Uses letters (upper and lower case) and numbers
- Optional special characters (`@ # $ % & * ! ?`)
- Guarantees at least one lowercase letter, one uppercase letter and one digit (and one special character if enabled)
- Input validation for non-numeric, too-short and too-long values
- Uses the `secrets` module for cryptographically secure randomness

## Requirements

- Python 3.6 or newer
- No external packages (standard library only)

## Usage

```bash
python password_generator.py
```

Example session:

```
========================================
     RANDOM PASSWORD GENERATOR
========================================
Enter password length (8-128): 12
Include special characters (@ # $ % & * ! ?)? (y/n): y

Your generated password:
  k7#Qm@x2Lp9T
```

## How it works

1. Imports `random`, `secrets` and `string` from Python's standard library.
2. Builds character pools from `string.ascii_lowercase`, `string.ascii_uppercase`, `string.digits` and an optional set of special characters.
3. Picks one character from each pool so every type is guaranteed.
4. Fills the remaining length with random picks from the combined pool.
5. Shuffles the result and joins it into the final password string.

## Why `secrets` instead of `random`?

Python's `random.choice()` is a pseudo-random generator and its output can be predicted if enough values are observed. The `secrets` module uses the operating system's secure random source, which is the right choice for passwords and tokens.

## Author

Built as part of the DecodeLabs Industrial Training program.

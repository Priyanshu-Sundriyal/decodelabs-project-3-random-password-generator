"""
Random Password Generator
Project 3 - DecodeLabs Python Programming Internship (Batch 2026)

Asks the user for a password length and generates a random, complex password
made of letters and numbers, with optional special characters.

Key skills: importing modules (random, secrets, string) and string manipulation.

Security note:
    The standard `random.choice()` uses a predictable pseudo-random generator
    (Mersenne Twister), which is not suitable for passwords. This program uses
    the `secrets` module (and `random.SystemRandom`) instead, which draw from
    the operating system's cryptographically secure random source.
"""

import random
import secrets
import string

MIN_LENGTH = 8
MAX_LENGTH = 128
SPECIAL_CHARACTERS = "@#$%&*!?"


def get_password_length() -> int:
    """Keep asking until the user enters a valid password length."""
    while True:
        raw = input(f"Enter password length ({MIN_LENGTH}-{MAX_LENGTH}): ").strip()

        try:
            length = int(raw)
        except ValueError:
            print("Invalid input. Please enter a whole number.\n")
            continue

        if length < MIN_LENGTH:
            print(f"Too short. Use at least {MIN_LENGTH} characters for a strong password.\n")
        elif length > MAX_LENGTH:
            print(f"Too long. The maximum supported length is {MAX_LENGTH}.\n")
        else:
            return length


def ask_yes_no(question: str) -> bool:
    """Ask a yes/no question and return True for yes, False for no."""
    while True:
        answer = input(f"{question} (y/n): ").strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("Please answer with 'y' or 'n'.\n")


def generate_password(length: int, use_special: bool = False) -> str:
    """
    Generate a random password of the given length.

    The password is guaranteed to contain at least one lowercase letter,
    one uppercase letter and one digit (plus one special character if
    `use_special` is True).
    """
    # Each required category contributes at least one character.
    categories = [string.ascii_lowercase, string.ascii_uppercase, string.digits]
    if use_special:
        categories.append(SPECIAL_CHARACTERS)

    if length < len(categories):
        raise ValueError(
            f"Length must be at least {len(categories)} to include every character type."
        )

    # Combined pool used to fill the remaining positions.
    pool = "".join(categories)

    # Step 1: guarantee one character from every category.
    password_chars = [secrets.choice(category) for category in categories]

    # Step 2: fill the rest from the full pool.
    password_chars += [secrets.choice(pool) for _ in range(length - len(password_chars))]

    # Step 3: shuffle so the guaranteed characters aren't always at the start.
    random.SystemRandom().shuffle(password_chars)

    return "".join(password_chars)


def main() -> None:
    print("=" * 40)
    print("     RANDOM PASSWORD GENERATOR")
    print("=" * 40)

    length = get_password_length()
    use_special = ask_yes_no("Include special characters (@ # $ % & * ! ?)?")

    password = generate_password(length, use_special)

    print("\nYour generated password:")
    print(f"  {password}")
    print("\nTip: store it in a password manager and never reuse it across sites.")


if __name__ == "__main__":
    main()

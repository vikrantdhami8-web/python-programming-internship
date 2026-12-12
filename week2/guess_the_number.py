"""Week 2 - Objective 3: Guess the Number game using while loop and random."""

import random


def play_guess_the_number(low: int = 1, high: int = 100) -> None:
    """Run an interactive number guessing game between `low` and `high`."""
    secret = random.randint(low, high)
    tries = 0

    print(f"=== Guess the Number Game ({low} to {high}) ===")
    print(f"I have picked a number between {low} and {high}. Try to guess it!")

    while True:
        raw = input(f"Enter your guess ({low}-{high}): ").strip()
        try:
            guess = int(raw)
        except ValueError:
            print("Please enter a valid whole number.")
            continue

        if guess < low or guess > high:
            print(f"Out of range! Enter a number between {low} and {high}.")
            continue

        tries += 1
        if guess > secret:
            print("Too high! Try a smaller number.")
        elif guess < secret:
            print("Too low! Try a larger number.")
        else:
            print(f"Congratulations! You guessed {secret} correctly in {tries} tries.")
            break


if __name__ == "__main__":
    play_guess_the_number()

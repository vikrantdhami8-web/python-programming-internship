"""Week 2 - Objective 1: Multiplication Table using a for loop."""


def print_multiplication_table(number: int, upto: int = 10) -> None:
    """Print the multiplication table of `number` from 1 to `upto`."""
    print(f"\n--- Multiplication Table of {number} ---")
    for i in range(1, upto + 1):
        print(f"{number} x {i:>2} = {number * i}")


def main() -> None:
    while True:
        raw = input("Enter an integer to print its multiplication table: ").strip()
        try:
            num = int(raw)
            break
        except ValueError:
            print("Invalid input. Please enter a whole number (e.g., 7).")

    print_multiplication_table(num)


if __name__ == "__main__":
    main()

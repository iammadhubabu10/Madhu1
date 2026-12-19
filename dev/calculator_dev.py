# Dev branch practice file: calculator_dev.py
# Run it with:  python3 calculator_dev.py


def add(a, b):
    """Return a + b."""
    return a + b


def subtract(a, b):
    """Return a - b."""
    return a - b


def average(numbers):
    """Return the average of a list of numbers."""
    total = 0
    for number in numbers:
        total = total + number
    return total / len(numbers)


def main():
    print("7 + 5 =", add(7, 5))
    print("7 - 5 =", subtract(7, 5))
    print("Average of [10, 20, 30, 40] =", average([10, 20, 30, 40]))
    print("This file was added in dev commit 2 and updated in dev commit 4.")


if __name__ == "__main__":
    main()

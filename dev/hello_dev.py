# Dev branch practice file: hello_dev.py
# Run it with:  python3 hello_dev.py


def greet(name):
    """Return a greeting for the given name."""
    return "Hello, " + name + "! Welcome to the dev branch."


def farewell(name):
    """Return a goodbye for the given name."""
    return "Goodbye, " + name + "! See you in the next commit."


def main():
    print(greet("Madhu"))
    print("This file was added in dev commit 1 and updated in dev commit 3.")
    print(farewell("Madhu"))


if __name__ == "__main__":
    main()

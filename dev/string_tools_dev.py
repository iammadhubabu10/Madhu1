# Dev branch practice file: string_tools_dev.py
# Run it with:  python3 string_tools_dev.py


def shout(text):
    """Return the text in UPPERCASE with an exclamation mark."""
    return text.upper() + "!"


def whisper(text):
    """Return the text in lowercase with trailing dots."""
    return text.lower() + "..."


def main():
    print(shout("dev branch"))
    print(whisper("DEV BRANCH"))
    print("This file was added in dev commit 3.")


if __name__ == "__main__":
    main()

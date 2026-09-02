import sys


def UpperCase(letter) -> int:
    """Return true if the character is Upper-Case."""
    return letter.isupper()


def LowerCase(letter) -> int:
    """Return true if the character is Lower-Case."""
    return letter.islower()


def PunctuationChar(letter) -> int:
    """Return 1 if the character is punctuation."""
    if not letter.isalnum() and not letter.isspace():
        return 1
    return 0


def Digits(letter) -> int:
    """Return true if the character is digit."""
    return letter.isdigit()


def Spaces(letter) -> int:
    """Return 1 if the character is space."""
    if letter.isspace() or letter == "\n":
        return 1
    return 0


def main():
    if len(sys.argv) > 2:
        print("AssertionError: more than one argument is provided")
        return
    elif len(sys.argv) < 2:
        print("What is the text to count?")
        input_arg = "Hello World!\n"
    elif len(sys.argv) == 2:
        input_arg = sys.argv[1]

    isUp = 0
    isLow = 0
    isDigit = 0
    isSpace = 0
    isPun = 0

    for letter in input_arg:
        isUp += UpperCase(letter)
        isLow += LowerCase(letter)
        isDigit += Digits(letter)
        isSpace += Spaces(letter)
        isPun += PunctuationChar(letter)

    print(f"The text contains {len(input_arg)} characters:")
    print(f"{isUp} upper letters")
    print(f"{isLow} lower letters")
    print(f"{isPun} punctuation marks")
    print(f"{isSpace} spaces")
    print(f"{isDigit} digits")


if __name__ == "__main__":
    main()

# The main() function is the entry point of a Python script. It is a regular function
# that we call when the program starts, and it usually contains the main logic of the
# application.
#
# The variable __name__ is a special built-in variable created by Python for every module.
# When a file is run directly, Python sets __name__ to "__main__", so the condition below
# executes and calls main(). When the file is imported by another Python file, __name__ is
# set to the module name instead, and the code inside this block does not run automatically.
#
# Python needs this mechanism because it allows the same file to be used both as a standalone
# program and as an importable module. This makes code reusable while still allowing scripts to
# run correctly when executed directly.
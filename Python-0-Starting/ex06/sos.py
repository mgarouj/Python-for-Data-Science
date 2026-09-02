# Import the sys module so we can read command-line arguments.
import sys


# This dictionary maps each character to its Morse code equivalent.
# For example: "A" -> ".-", "B" -> "-...", and space -> "/".
MORSE_CODE = {
    " ": "/",
    "A": ".-",
    "B": "-...",
    "C": "-.-.",
    "D": "-..",
    "E": ".",
    "F": "..-.",
    "G": "--.",
    "H": "....",
    "I": "..",
    "J": ".---",
    "K": "-.-",
    "L": ".-..",
    "M": "--",
    "N": "-.",
    "O": "---",
    "P": ".--.",
    "Q": "--.-",
    "R": ".-.",
    "S": "...",
    "T": "-",
    "U": "..-",
    "V": "...-",
    "W": ".--",
    "X": "-..-",
    "Y": "-.--",
    "Z": "--..",
    "0": "-----",
    "1": ".----",
    "2": "..---",
    "3": "...--",
    "4": "....-",
    "5": ".....",
    "6": "-....",
    "7": "--...",
    "8": "---..",
    "9": "----.",
}


# This function takes a text string and converts it to Morse code.
# It loops through each character, converts it to uppercase, checks if it exists
# in the MORSE_CODE dictionary, and stores the result in a list.
def encode_text(text: str) -> str:
    encoded = []  # Temporary list to store Morse code for each character.
    for char in text:
        key = char.upper()  # Convert lowercase letters to uppercase.
        if key not in MORSE_CODE:
            raise ValueError(f"Unsupported character: {char}")
        encoded.append(MORSE_CODE[key])
    return " ".join(encoded)  # Join the encoded characters with spaces.


# The main function is the program's entry point.
# It checks that exactly one argument was given from the command line.
def main():
    if len(sys.argv) != 2:
        print("AssertionError: the arguments are bad")
        return

    # Try to encode the provided input. If the input contains unsupported characters,
    # catch the error and print the same message as required.
    try:
        print(encode_text(sys.argv[1]))
    except ValueError:
        print("AssertionError: the arguments are bad")


# This special condition ensures that main() runs only when the file is executed directly.
# If this file is imported by another Python file, this block will not execute automatically.
if __name__ == "__main__":
    main()
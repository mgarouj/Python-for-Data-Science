import sys


def filter_string(string_arg, min_length):
    """Return words longer than min_length from string_arg."""
    words = string_arg.split()
    return [word for word in words if len(word) > min_length]


def main() -> None:
    if len(sys.argv) != 3:
        print("AssertionError: the arguments are bad")
        return

    try:
        min_length = int(sys.argv[2])
    except ValueError:
        print("AssertionError: the arguments are bad")
        return

    print(filter_string(sys.argv[1], min_length))


if __name__ == "__main__":
    main()


# Exercise: receive a string and an integer, then display the list of words
# whose length is greater than the given integer.
import sys

if len(sys.argv) > 2:
    print("AssertionError: argument is not an integer")
elif len(sys.argv) == 2:
    try:
        num = int(sys.argv[1])
        if num % 2 == 0:
            print("I'm Even.")
        else:
            print("I'm Odd.")
    except:
        print("AssertionError: more than one argument is provided")

# sys.argv is a list that contains all command-line arguments passed to the script.
# Example:
#   python3 whatis.py 7
#   sys.argv == ['whatis.py', '7']
#
# - sys.argv[0] is the name of the script itself
# - sys.argv[1] is the first argument provided by the user
# - if more arguments are passed, len(sys.argv) becomes greater than 2
#
# This means we can read user input directly from the terminal and use it in the program.


from typing import Any


def NULL_not_found(object: Any) -> int:
    if object is None:
        print(f"Nothing: None {type(object)}")
        return 0
    if isinstance(object, float):
        print(f"Cheese: nan {type(object)}")
        return 0
    if isinstance(object, bool):
        print(f"Fake: False {type(object)}")
        return 0
    if isinstance(object, int):
        print(f"Zero: 0 {type(object)}")
        return 0
    if isinstance(object, str):
        print(f"Empty: {type(object)}")
        return 1
    print("Type not Found")
    return 0

# Explanation of the special values used in this exercise:
# - None: represents the absence of value. It is not equal to 0, False, or an empty string.
# - float("NaN"): NaN means "Not a Number". It is a special floating-point value used
#   to represent undefined numeric results, different from normal numbers.
# - 0: is an integer zero. It is a valid number, not the same as None or False.
# - "": an empty string is a string with length 0. It is not None and not False.
# - False: is a boolean value. In Python, bool is a subclass of int, but it is conceptually
#   different from 0 and 1. False is used for logical operations, not as a missing value.
# - The function categorizes these values to show how Python distinguishes between different
#   conceptually "empty" or "false-like" values, even though some of them may look similar.
# - A normal string like "Brian" is not one of the special values above, so it falls into the
#   default case and prints: "Type not Found".
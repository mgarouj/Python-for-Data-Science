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
import json
from functools import wraps
from typing import Callable, Any


def to_json(func: Callable[..., Any]) -> Callable[..., str]:
    """
    Decorator that converts the return value of a function to JSON format.

    Args:
        func: Function to decorate.

    Returns:
        Wrapped function that returns JSON string representation of the original result.
    """
    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> str:
        result = func(*args, **kwargs)
        return json.dumps(result, ensure_ascii=False)

    return wrapper


@to_json
def get_user_info(name: str, age: int) -> dict:
    """Return user information as a dictionary."""
    return {"name": name, "age": age}


@to_json
def get_numbers_list(start: int, end: int) -> list:
    """Return a list of numbers in the specified range."""
    return list(range(start, end + 1))


@to_json
def get_string_result(text: str, multiplier: int) -> str:
    """Return a string repeated multiple times."""
    return text * multiplier


@to_json
def get_tuple_data() -> tuple:
    """Return a tuple of mixed data types."""
    return (1, "hello", 3.14, True, None)


@to_json
def get_nested_structure() -> dict:
    """Return a complex nested data structure."""
    return {
        "users": [
            {"id": 1, "name": "Alice", "active": True},
            {"id": 2, "name": "Bob", "active": False}
        ],
        "total": 2,
        "metadata": {"created": "2024-01-01", "version": 1.0}
    }


def main() -> None:
    """Demonstrate various examples of the to_json decorator with user input."""
    print("Choose a function to test:")
    print("1. Get user info")
    print("2. Get numbers list")
    print("3. Get repeated string")
    print("4. Get tuple data")
    print("5. Get nested structure")

    choice = input("Enter your choice (1-5): ").strip()

    match choice:
        case "1":
            name = input("Enter name: ")
            try:
                age = int(input("Enter age: "))
                print(get_user_info(name, age))
            except ValueError:
                print("Invalid input. Age must be an integer.")

        case "2":
            try:
                start = int(input("Enter start number: "))
                end = int(input("Enter end number: "))
                if start > end:
                    print("Start must be less than or equal to end.")
                else:
                    print(get_numbers_list(start, end))
            except ValueError:
                print("Invalid input. Please enter valid integers.")

        case "3":
            text = input("Enter text: ")
            try:
                multiplier = int(input("Enter multiplier: "))
                print(get_string_result(text, multiplier))
            except ValueError:
                print("Invalid input. Multiplier must be an integer.")

        case "4":
            print(get_tuple_data())

        case "5":
            print(get_nested_structure())

        case _:
            print("Invalid choice. Please enter a number between 1 and 5.")


if __name__ == "__main__":
    main()

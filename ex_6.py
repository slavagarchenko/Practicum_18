from functools import wraps
from typing import Callable, Any


def print_result(func: Callable[[Any], Any]) -> Callable[[Any], Any]:
    """
    Decorator that prints the result of a function with a single parameter.

    Args:
        func: Function to decorate (must accept exactly one parameter).

    Returns:
        Wrapped function that prints its result before returning it.
    """
    @wraps(func)
    def wrapper(param: Any) -> Any:
        result = func(param)
        print(result)
        return result

    return wrapper


@print_result
def square(x: int) -> int:
    """Return the square of a number."""
    return x * x


@print_result
def double_text(text: str) -> str:
    """Return the text repeated twice."""
    return text * 2


def main() -> None:
    """Main function to demonstrate the decorator with user input."""
    print("Choose a function:")
    print("1. Square a number")
    print("2. Double text")

    choice = input("Enter your choice (1 or 2): ").strip()

    match choice:
        case "1":
            try:
                number = int(input("Enter a number: "))
                square(number)
            except ValueError:
                print("Invalid input. Please enter a valid integer.")

        case "2":
            text = input("Enter text: ")
            double_text(text)

        case _:
            print("Invalid choice. Please enter 1 or 2.")


if __name__ == "__main__":
    main()

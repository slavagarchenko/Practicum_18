import logging
from functools import wraps
from typing import Callable, Any
from datetime import datetime
import traceback


def log_exceptions(log_file: str) -> Callable:
    """
    Decorator that logs exceptions to a file with timestamp and exception type.

    Args:
        log_file: Path to the log file where exceptions will be recorded.

    Returns:
        Decorated function that logs any exceptions that occur during execution.
    """
    logging.basicConfig(
        filename=log_file,
        level=logging.ERROR,
        format='%(asctime)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )

    def decorator(func: Callable[..., Any]) -> Callable[..., Any]:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            try:
                return func(*args, **kwargs)
            except Exception as e:
                error_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                exception_type = type(e).__name__
                error_message = str(e)
                stack_trace = traceback.format_exc()

                log_entry = (
                    f"Timestamp: {error_time} | "
                    f"Exception Type: {exception_type} | "
                    f"Message: {error_message}\n"
                    f"Stack Trace:\n{stack_trace}"
                )

                logging.error(log_entry)

                raise

        return wrapper

    return decorator


@log_exceptions("exceptions.log")
def divide_numbers(a: float, b: float) -> float:
    """Divide two numbers."""
    return a / b


@log_exceptions("exceptions.log")
def get_list_element(data: list, index: int) -> Any:
    """Get element from list by index."""
    return data[index]


@log_exceptions("exceptions.log")
def convert_to_int(value: str) -> int:
    """Convert string to integer."""
    return int(value)


@log_exceptions("exceptions.log")
def access_dictionary_key(data: dict, key: str) -> Any:
    """Access dictionary key."""
    return data[key]


def main() -> None:
    """Demonstrate the log_exceptions decorator with user input."""
    print("Choose a function to test exception logging:")
    print("1. Divide numbers (division by zero)")
    print("2. Get list element (index out of range)")
    print("3. Convert to integer (invalid conversion)")
    print("4. Access dictionary key (missing key)")

    choice = input("Enter your choice (1-4): ").strip()

    match choice:
        case "1":
            try:
                a = float(input("Enter first number: "))
                b = float(input("Enter second number: "))
                result = divide_numbers(a, b)
                print(f"Result: {result}")
            except ZeroDivisionError:
                print("ZeroDivisionError occurred and was logged")
            except ValueError:
                print("Invalid input. Please enter valid numbers.")

        case "2":
            try:
                list_input = input("Enter list elements (comma-separated): ")
                data = [int(x.strip()) for x in list_input.split(",")]
                index = int(input("Enter index to access: "))
                result = get_list_element(data, index)
                print(f"Element at index {index}: {result}")
            except IndexError:
                print("IndexError occurred and was logged")
            except ValueError:
                print("Invalid input. Please enter valid integers.")

        case "3":
            try:
                value = input("Enter a string to convert to integer: ")
                result = convert_to_int(value)
                print(f"Converted value: {result}")
            except ValueError:
                print("ValueError occurred and was logged")

        case "4":
            try:
                dict_input = input(
                    "Enter dictionary (format: key1:value1,key2:value2): ")
                data = {}
                for item in dict_input.split(","):
                    if ":" in item:
                        key, val = item.split(":", 1)
                        data[key.strip()] = val.strip()

                key = input("Enter key to access: ")
                result = access_dictionary_key(data, key)
                print(f"Value: {result}")
            except KeyError:
                print("KeyError occurred and was logged")
            except Exception:
                print("Invalid dictionary format.")

        case _:
            print("Invalid choice. Please enter a number between 1 and 4.")

    print(f"\nCheck 'exceptions.log' for detailed error information.")


if __name__ == "__main__":
    main()

import time
import threading
from functools import wraps
from typing import Callable, Any, Optional


def limit_execution(max_time: Optional[float] = None,
                    max_calls: Optional[int] = None,
                    time_window: Optional[float] = None) -> Callable:
    """
    Decorator that limits function execution time and call rate.

    Args:
        max_time: Maximum allowed execution time in seconds.
        max_calls: Maximum number of calls allowed within time_window.
        time_window: Time window in seconds for rate limiting.

    Returns:
        Decorated function with execution limits.
    """
    def decorator(func: Callable[..., Any]) -> Callable[..., Any]:
        call_timestamps = []

        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            if max_calls is not None and time_window is not None:
                current_time = time.time()

                call_timestamps[:] = [ts for ts in call_timestamps
                                      if current_time - ts <= time_window]

                if len(call_timestamps) >= max_calls:
                    raise RuntimeError(
                        f"Rate limit exceeded: maximum {max_calls} calls "
                        f"per {time_window} seconds"
                    )

                call_timestamps.append(current_time)

            if max_time is not None:
                result_container = []
                exception_container = []

                def target() -> None:
                    try:
                        result_container.append(func(*args, **kwargs))
                    except Exception as e:
                        exception_container.append(e)

                thread = threading.Thread(target=target)
                thread.daemon = True
                thread.start()
                thread.join(max_time)

                if thread.is_alive():
                    raise TimeoutError(
                        f"Function execution exceeded time limit of {max_time} seconds"
                    )

                if exception_container:
                    raise exception_container[0]

                return result_container[0]

            return func(*args, **kwargs)

        return wrapper

    return decorator


@limit_execution(max_time=2)
def slow_operation(duration: float) -> str:
    """Simulate a slow operation."""
    time.sleep(duration)
    return f"Completed in {duration} seconds"


@limit_execution(max_calls=3, time_window=5)
def limited_api_call(endpoint: str) -> str:
    """Simulate an API call with rate limiting."""
    return f"API call to {endpoint} executed"


@limit_execution(max_time=1, max_calls=2, time_window=3)
def combined_limits(data: str) -> str:
    """Function with both time and rate limits."""
    time.sleep(0.5)
    return f"Processed: {data}"


def main() -> None:
    """Demonstrate the limit_execution decorator with user input."""
    print("Choose a scenario to test:")
    print("1. Time limit (slow operation)")
    print("2. Rate limit (API calls)")
    print("3. Combined limits (time + rate)")
    print("4. No limits (unlimited function)")

    choice = input("Enter your choice (1-4): ").strip()

    match choice:
        case "1":
            print("\n" + "=" * 60)
            print("SCENARIO 1: Time Limit")
            print("=" * 60)
            try:
                duration = float(input("Enter duration in seconds: "))
                print(f"Calling slow_operation({duration}) with max_time=2...")
                result = slow_operation(duration)
                print(f"Result: {result}")
            except TimeoutError as e:
                print(f"TimeoutError: {e}")
            except ValueError:
                print("Invalid input. Please enter a valid number.")
            except Exception as e:
                print(f"Error: {e}")

        case "2":
            print("\n" + "=" * 60)
            print("SCENARIO 2: Rate Limit")
            print("=" * 60)
            try:
                num_calls = int(
                    input("Enter number of API calls to simulate: "))
                delay = float(input("Enter delay between calls in seconds: "))

                for i in range(1, num_calls + 1):
                    try:
                        result = limited_api_call(f"/api/data/{i}")
                        print(f"Call {i}: {result}")
                        if i < num_calls:
                            time.sleep(delay)
                    except RuntimeError as e:
                        print(f"Call {i}: RuntimeError - {e}")
            except ValueError:
                print("Invalid input. Please enter valid numbers.")

        case "3":
            print("\n" + "=" * 60)
            print("SCENARIO 3: Combined Limits")
            print("=" * 60)
            print("Limits: max_time=1 sec, max_calls=2 per 3 sec")
            try:
                num_calls = int(input("Enter number of calls to simulate: "))
                delay = float(input("Enter delay between calls in seconds: "))

                for i in range(1, num_calls + 1):
                    try:
                        data = input(f"Enter data for call {i}: ")
                        result = combined_limits(data)
                        print(f"Call {i}: {result}")
                        if i < num_calls:
                            time.sleep(delay)
                    except (TimeoutError, RuntimeError) as e:
                        print(f"Call {i}: {type(e).__name__} - {e}")
            except ValueError:
                print("Invalid input. Please enter valid numbers.")

        case "4":
            print("\n" + "=" * 60)
            print("SCENARIO 4: No Limits")
            print("=" * 60)

            @limit_execution()
            def unlimited_function(value: int) -> int:
                """Function without any limits."""
                time.sleep(0.1)
                return value * value

            try:
                num_calls = int(input("Enter number of calls: "))

                for i in range(1, num_calls + 1):
                    result = unlimited_function(i)
                    print(f"Unlimited call {i}: {result}")
            except ValueError:
                print("Invalid input. Please enter a valid integer.")

        case _:
            print("Invalid choice. Please enter a number between 1 and 4.")


if __name__ == "__main__":
    main()

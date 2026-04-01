def sum_multiples_in_range(a: int, b: int, c: int, d: int) -> int:
    """
    Calculate sum of natural numbers in range [a, b] that are multiples of both c and d.

    Args:
        a: Start of interval (inclusive).
        b: End of interval (inclusive).
        c: First divisor.
        d: Second divisor.

    Returns:
        Sum of numbers divisible by both c and d.
    """
    numbers = range(a, b + 1)

    def is_multiple_of_both(x): return x % c == 0 and x % d == 0

    filtered_numbers = list(filter(is_multiple_of_both, numbers))

    return sum(filtered_numbers)


if __name__ == "__main__":
    result = sum_multiples_in_range(1, 20, 2, 3)
    print(f"Sum of numbers divisible by both 2 and 3 in [1, 20]: {result}")

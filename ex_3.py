def count_numbers_not_multiple_ending_with(a: int, b: int, c: int, d: int) -> int:
    """
    Count numbers in range [a, b] that are not multiples of c and end with digit d.

    Args:
        a: Start of interval (inclusive).
        b: End of interval (inclusive).
        c: Divisor (numbers not divisible by c are counted).
        d: Ending digit (0-9).

    Returns:
        Count of numbers satisfying both conditions.
    """
    numbers = range(a, b + 1)

    def check_conditions(x: int) -> bool:
        return x % c != 0 and x % 10 == d

    filtered_numbers = list(filter(check_conditions, numbers))

    return len(filtered_numbers)


if __name__ == "__main__":
    result = count_numbers_not_multiple_ending_with(1, 20, 3, 5)
    print(f"Count: {result}")

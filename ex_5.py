from functools import reduce
import math
from typing import List


def is_perfect_square(n: int) -> bool:
    """
    Check if a number is a perfect square.

    Args:
        n: Number to check.

    Returns:
        True if the number is a perfect square, False otherwise.
    """
    if n < 0:
        return False
    root = int(math.sqrt(n))
    return root * root == n


def product_of_perfect_squares_multiple_of_c(a: int, b: int, c: int) -> int:
    """
    Calculate product of numbers in range [a, b] that are perfect squares and multiples of c.

    Args:
        a: Start of interval (inclusive).
        b: End of interval (inclusive).
        c: Divisor (numbers must be divisible by c).

    Returns:
        Product of numbers satisfying both conditions.
        Returns 1 if no such numbers exist.
    """
    numbers = range(a, b + 1)

    def conditions(x: int) -> bool:
        return is_perfect_square(x) and x % c == 0

    filtered_numbers = list(filter(conditions, numbers))

    if not filtered_numbers:
        return 1

    product = reduce(lambda x, y: x * y, filtered_numbers)

    return product


def main() -> None:
    """Main function to read input, calculate product, and display result."""
    a = int(input())
    b = int(input())
    c = int(input())

    result = product_of_perfect_squares_multiple_of_c(a, b, c)

    print(result)


if __name__ == "__main__":
    main()

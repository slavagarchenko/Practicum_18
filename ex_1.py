def count_uppercase_in_range(text: str, i: int, j: int) -> int:
    """
    Count uppercase characters in a string from index i to j inclusive.
    Character numbering starts from 1.

    Args:
        text: Input string to process.
        i: Start position (1-based, inclusive).
        j: End position (1-based, inclusive).

    Returns:
        Number of uppercase characters in the specified range.
    """
    start_index = i - 1
    end_index = j

    substring = text[start_index:end_index]

    uppercase_chars = list(filter(str.isupper, substring))

    return len(uppercase_chars)


if __name__ == "__main__":
    test_string = "Hello World!"
    result = count_uppercase_in_range(test_string, 2, 8)
    print(f"Result: {result}")

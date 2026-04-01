import json
from typing import List, Union


def sort_by_numeric_descending(data: List[List[Union[str, int]]]) -> List[List[Union[str, int]]]:
    """
    Sort a list of lists by the second element (numeric value) in descending order.

    Each inner list contains a string as first element and a number as second element.

    Args:
        data: List of lists in format [[str, int], [str, int], ...].

    Returns:
        Sorted list in non-increasing order of numeric values.
    """
    return sorted(data, key=lambda x: x[1], reverse=True)


def main() -> None:
    """Main function to read JSON input, sort, and display result."""
    json_input = input()

    parsed_data = json.loads(json_input)

    sorted_data = sort_by_numeric_descending(parsed_data)

    print(sorted_data)


if __name__ == "__main__":
    main()

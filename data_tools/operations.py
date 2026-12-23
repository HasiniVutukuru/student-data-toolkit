def count_words(text: str) -> int:
    """Count the number of words in a sentence."""
    if not isinstance(text, str):
        raise TypeError("Input must be a string")

    return len(text.split())


def find_maximum(numbers: list) -> int | float:
    """Find the largest number in a list."""
    if not numbers:
        raise ValueError("List cannot be empty")

    if not all(isinstance(n, (int, float)) and not isinstance(n, bool) for n in numbers):
        raise TypeError("All elements must be numbers")

    return max(numbers)


def filter_even(numbers: list) -> list:
    """Return only even numbers from a list."""
    if not all(isinstance(n, int) and not isinstance(n, bool) for n in numbers):
        raise TypeError("All elements must be integers")

    return [n for n in numbers if n % 2 == 0]
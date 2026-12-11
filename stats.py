def get_num_words(text: str) -> int:
    """Return the total number of whitespace-separated words in ``text``."""
    return len(text.split())


def get_char_counts(text: str) -> dict[str, int]:
    """Return a case-insensitive frequency map of every character in ``text``."""
    counts: dict[str, int] = {}
    for char in text.lower():
        counts[char] = counts.get(char, 0) + 1
    return counts


def _sort_by_count(item: dict[str, int]) -> int:
    return item["num"]


def get_sorted_char_list(char_counts: dict[str, int]) -> list[dict]:
    """Return alphabetic characters sorted by frequency, descending."""
    characters = [
        {"char": char, "num": count}
        for char, count in char_counts.items()
        if char.isalpha()
    ]
    characters.sort(key=_sort_by_count, reverse=True)
    return characters

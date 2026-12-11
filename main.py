import sys

from stats import get_char_counts, get_num_words, get_sorted_char_list


def get_book_text(filepath: str) -> str:
    """Read and return the full contents of the book at ``filepath``."""
    with open(filepath, encoding="utf-8") as f:
        return f.read()


def print_report(filepath: str, text: str) -> None:
    """Print the BookBot analysis report for ``text`` read from ``filepath``."""
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {filepath}...")
    print("----------- Word Count ----------")
    print(f"Found {get_num_words(text)} total words")
    print("--------- Character Count -------")
    for entry in get_sorted_char_list(get_char_counts(text)):
        print(f"{entry['char']}: {entry['num']}")
    print("============= END ===============")


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    filepath = sys.argv[1]
    text = get_book_text(filepath)
    print_report(filepath, text)


if __name__ == "__main__":
    main()

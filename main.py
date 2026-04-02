import sys
from stats import get_num_words, get_num_characters, get_sorted_list_of_dictionaries

def get_book_text(filepath) -> str:
    f = open(filepath)
    file_contents = f.read()
    f.close()
    return file_contents
        
def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    filepath = sys.argv[1]
    book_text = get_book_text(filepath)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {filepath}...")
    print("----------- Word Count ----------")
    print(get_num_words(book_text))
    print("--------- Character Count -------")
    dictionary = get_num_characters(book_text)
    characters = get_sorted_list_of_dictionaries(dictionary)
    for character in characters:
        char = character["char"]
        num = character["num"]
        print(f"{char}: {num}")
    print("============= END ===============")

if __name__ == "__main__":
    main()
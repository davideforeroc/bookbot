def get_num_words(file_contents) -> str:
    file_contents = file_contents.split()
    return f"Found {len(file_contents)} total words"

def get_num_characters(file_contents: str) -> dict:
    dictionary = {}
    for i in file_contents.lower():
        if i not in dictionary:
            dictionary[i] = 1
        else:
            dictionary[i] += 1
    return dictionary

def sort_on(items):
    return items["num"]

def sort_list(dict_list: list) -> list:
    return dict_list.sort(reverse=True, key=sort_on)

def get_sorted_list_of_dictionaries(dictionary: dict) -> list:
    characters = []
    for key in dictionary:
        if str(key).isalpha():
            character = {"char": key, "num": dictionary[key]}
            characters.append(character)
    sort_list(characters)
    return characters
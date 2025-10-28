import sys

def get_words_count(path_to_file):
    with open(path_to_file) as f:
        file_contents = ""
        words_count = []
        file_contents = f.read()
        words_count = file_contents.split()
    print(f"Found {len(words_count)} total words")

def get_characters_count(path_to_file):
    with open(path_to_file) as f:
        char_count = {}
        file_contents = ""
        file_contents = f.read()
        file_contents = file_contents.lower()
        for char in file_contents:
            if char not in char_count:
                char_count[char] = 1
            else:
                char_count[char] += 1        
    return char_count

def dict_to_sorted_list():
    listed_char_count = []
    char_count = get_characters_count(sys.argv[1])
    for char in char_count:
        listed_char_count.append({"char": char, "num": char_count[char]})
    listed_char_count.sort(reverse=True, key=sort_on)
    for d in listed_char_count:
        if d["char"].isalpha() == True:
            print(f"{d["char"]}: {d["num"]}")
        else:
            continue

def sort_on(items):
    return items["num"]


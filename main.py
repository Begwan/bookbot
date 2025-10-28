from stats import get_words_count, get_characters_count, dict_to_sorted_list
import sys

def main():
    if len(sys.argv) == 2:
        print("============ BOOKBOT ============")
        print(f"Analyzing book found at {sys.argv[1]}...")
        print("----------- Word Count ----------")
        get_words_count(sys.argv[1])
        print("--------- Character Count -------")
        get_characters_count(sys.argv[1])
        dict_to_sorted_list()
        print("============= END ===============")
    else:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

main()
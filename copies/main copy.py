import sys
from stats import get_word_count, get_character_count, get_num, dict_list

link_list = sys.argv[:2]
link = sys.argv[1:2:]
if len(link_list) < 2:
    sys.stdout.write(f"Usage: python3 main.py {link}")
    sys.exit(1)

word_count = get_word_count(link_list[1])

def main(file):

    counts = get_character_count(link_list[1])
    sorted_chars = dict_list(counts)

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {link}...")
    print("----------- Word Count ----------")
    print(f"Found {word_count[2]} total words")
    print("--------- Character Count -------")
    for item in sorted_chars:
        print(f"{item['char']}: {item['num']}")
    print("============= END ===============")

main(sys.argv[1])


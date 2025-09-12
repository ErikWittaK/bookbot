
def get_word_count(file):
    with open(file) as f:
        reader = f.read()
        splitter = reader.split()
        total_words = len(splitter)

        return reader, splitter, total_words

def get_character_count(file):
    chars = {
    'a': 0, 'b': 0, 'c': 0, 'd': 0, 'e': 0, 'f': 0, 'g': 0, 'h': 0, 'i': 0,
    'j': 0, 'k': 0, 'l': 0, 'm': 0, 'n': 0, 'o': 0, 'p': 0, 'q': 0, 'r': 0,
    's': 0, 't': 0, 'u': 0, 'v': 0, 'w': 0, 'x': 0, 'y': 0, 'z': 0,
    '0': 0, '1': 0, '2': 0, '3': 0, '4': 0, '5': 0, '6': 0, '7': 0, '8': 0, '9': 0,
    ' ': 0, '\n': 0,
    '!': 0, '"': 0, '#': 0, '$': 0, '%': 0, '&': 0, "'": 0, '(': 0, ')': 0,
    '*': 0, '+': 0, ',': 0, '-': 0, '.': 0, '/': 0, ':': 0, ';': 0, '<': 0, '=': 0,
    '>': 0, '?': 0, '@': 0, '[': 0, '\\': 0, ']': 0, '^': 0, '_': 0, '`': 0,
    '{': 0, '|': 0, '}': 0, '~': 0
}
    text = get_word_count(file)[0].lower()
    for key, value in chars.items():
        for word in text:
            for letter in word:
                if key == letter:
                    chars[key] += 1
    return chars

main_dictionary = get_character_count("books/frankenstein.txt")

def get_num(item):
    return item["num"]

def dict_list(dics):
    big_dic_list = []

    for k, v in dics.items():
        if k.isalpha():
            dic_appender = {"char" : k, "num" : v}
            big_dic_list.append(dic_appender)
        else:
            continue

    sort_list = sorted(big_dic_list, key=get_num, reverse=True)
    return sort_list

dict_list(main_dictionary)
        



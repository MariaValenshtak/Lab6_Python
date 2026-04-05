import re


UKRAINIAN_ALPHABET = "абвгґдеєжзиіїйклмнопрстуфхцчшщьюя"
LATIN_ALPHABET = "abcdefghijklmnopqrstuvwxyz"


def word_priority(word: str):
    """
    Повертає ключ сортування:
    0 - українські слова
    1 - латинські слова
    2 - усе інше
    """
    cleaned = re.sub(r"[^\w’'-]", "", word, flags=re.UNICODE)
    lowered = cleaned.lower()

    if not lowered:
        return (2, "")

    first_letter = lowered[0]

    if first_letter in UKRAINIAN_ALPHABET:
        return (0, lowered)
    elif first_letter in LATIN_ALPHABET:
        return (1, lowered)
    else:
        return (2, lowered)


def main():
    filename = "text.txt"

    with open(filename, "r", encoding="utf-8") as file:
        text = file.read()

    print("Початковий текст:\n")
    print(text)

    words = text.split()

    sorted_words = sorted(words, key=word_priority)

    print("\nВідсортований список слів:\n")
    print(sorted_words)

    print("\nВідсортований текст:\n")
    print(" ".join(sorted_words))


if __name__ == "__main__":
    main()
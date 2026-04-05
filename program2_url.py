from urllib.parse import unquote
import pyperclip


def main():
    encoded_url = input("Введіть закодоване посилання: ").strip()

    decoded_url = unquote(encoded_url)

    print("\nРозкодоване посилання:")
    print(decoded_url)

    pyperclip.copy(decoded_url)
    print("\nПосилання скопійовано в буфер обміну.")


if __name__ == "__main__":
    main()
    
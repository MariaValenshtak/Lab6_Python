import json


def main():
    students = {
        "Іваненко": ["Марія", "Олександрівна", 2004],
        "Петренко": ["Ірина", "Василівна", 2003],
        "Шевченко": ["Олег", "Ігорович", 2002],
        "Ковальчук": ["Наталія", "Петрівна", 2004],
        "Бондаренко": ["Андрій", "Сергійович", 2001],
        "Мельник": ["Оксана", "Іванівна", 2005],
        "Ткаченко": ["Дмитро", "Олександрович", 2003],
        "Кравченко": ["Юлія", "Миколаївна", 2002],
        "Савченко": ["Вікторія", "Андріївна", 2004],
        "Лисенко": ["Максим", "Романович", 2001]
    }

    filename = "students.json"

    with open(filename, "w", encoding="utf-8") as file:
        json.dump(students, file, ensure_ascii=False, indent=4)

    print("Дані записано у файл students.json")

    with open(filename, "r", encoding="utf-8") as file:
        loaded_students = json.load(file)

    print("\nПрочитані дані з JSON файлу:")
    for surname, data in loaded_students.items():
        print(f"{surname}: {data[0]} {data[1]}, {data[2]} р.н.")


if __name__ == "__main__":
    main()
def addBook() :
    nameBook = input("Назва книги:")
    author = input("Автор книги: ")
    with open("library.txt", "a", encoding="utf-8") as fileHandler:
        fileHandler.write(f"{nameBook};{author}\n")
    print("Книгу додано!")

def showBooks():
    try:
        with open("library.txt" , "r", encoding="utf-8") as fileHandler:
            books = fileHandler.readlines()
            if not books:
                print("Бібліотека порожня!")
            else:
                for book in books:
                    nameBook, author = book.strip().split(";")
                    print(f"{nameBook} -- {author}")
    except FileNotFoundError:
        print("Бібліотека ще не створено!")


def searchAuthor():
    author = input("Ім'я автора: ")
    found = False
    try:
        with open("library.txt", "r", encoding="utf-8") as fileHandler:
            for line in fileHandler:
                nameBook, a = line.strip().split(";")
                if a.lower() == author.lower():
                    print(f"{nameBook} -- {a}")
                    found = True
        if not found:
            print("Книг цього автору не знайдено!")
    except FileNotFoundError:
        print("Бібліотеку ще не створено!")

def delBook():
    nameDel = input("Введіть назву книги яку потрібно видалити: ")
    try:
        with open("library.txt", "r", encoding="utf-8") as fileHandler:
         books = fileHandler.readlines()
        with open("library.txt", "w", encoding="utf-8") as fileHandler:
            deleted = False
            for line in books:
                title, author = line.strip().split(";")
                if title.lower() != nameDel.lower():
                    fileHandler.write(line)
                else:
                    deleted = True
        if deleted:
            print("Книгу видалено.")
        else:
            print("Такої книги немає.")
    except FileNotFoundError:
        print("Бібліотека ще не створена.")

while True:
    print("""
    --- Меню ---
    1 - Додати книгу
    2 - Переглянути всі книги
    3 - Пошук книги за автором
    4 - Видалити книгу
    0 - Вихід
    """)
    choise = input("Ваш вибір: ")

    if choise == "1":
        addBook()
    elif choise == "2":
        showBooks()
    elif choise == "3":
        searchAuthor()
    elif choise == "4":
        delBook()
    elif choise == "0":
        print("Програму завершено!")
        break
    else:
        print("Невірна команда!")



from book import Book

books = []

while True:
    print("\n===== Library Menu =====")
    print("1. Add Book")
    print("2. Show Books")
    print("3. Search Book")
    print("4. Exit")

    choice = input("Choose: ")

    if choice == "1":
        title = input("Book title: ")
        author = input("Author: ")

        books.append(Book(title, author))
        print("Book added.")

    elif choice == "2":
        if len(books) == 0:
            print("No books available.")
        else:
            for book in books:
                print(book)

    elif choice == "3":
        title = input("Enter title: ")

        for book in books:
            if book.title.lower() == title.lower():
                print(book)
                break
        else:
            print("Book not found.")

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice.")

books = {
    "978001": {
        "title": "Data Structures", 
        "author": "John Smith",
        "category": "Computer Science",
        "available": True
    }
}

title_index = {}



def add_book(isbn, title, author, category):
    if isbn in books:                                   
        return f"Error: ISBN {isbn} already exists"
    books[isbn] = {
        "title": title,
        "author": author,
        "category": category,
        "available": True                               
    }
    title_index[title.lower()] = isbn                   
    return f"Book '{title}' ({isbn}) added"



def search_isbn(isbn):
    if isbn not in books:                               
        return None
    return books[isbn]


def show_book(isbn):
    if isbn not in books:
        print(f"No book with ISBN {isbn}")
        return
    b = books[isbn]
    status = "Available" if b["available"] else "Borrowed"
    print(f"\nISBN:      {isbn}")
    print(f"Title:     {b['title']}")
    print(f"Author:    {b['author']}")
    print(f"Category:  {b['category']}")
    print(f"Status:    {status}")



def search_title(title):
    key = title.lower()
    if key in title_index:
        return title_index[key]
    matches = [isbn for isbn, b in books.items()
               if key in b["title"].lower()]
    return matches[0] if matches else None


def borrow(isbn):
    if isbn not in books:
        return f"Error: No book with ISBN {isbn}"
    if not books[isbn]["available"]:                    
        return f"Error: '{books[isbn]['title']}' is already borrowed"
    books[isbn]["available"] = False                   
    return f"Borrowed '{books[isbn]['title']}'"


def return_book(isbn):
    if isbn not in books:
        return f"Error: No book with ISBN {isbn}"
    if books[isbn]["available"]:                        
        return f"Error: '{books[isbn]['title']}' is not borrowed"
    books[isbn]["available"] = True
    return f"Returned '{books[isbn]['title']}'"


def available_books():
    avail = [(isbn, b) for isbn, b in books.items() if b["available"]]
    if not avail:
        print("No books currently available.")
        return
    print("\nAvailable books:")
    print(f"{'ISBN':<10} {'Title':<25} {'Author':<18} {'Category'}")
    print("-" * 75)
    for isbn, b in avail:
        print(f"{isbn:<10} {b['title']:<25} {b['author']:<18} {b['category']}")


def borrowed_books():
    borrowed = [(isbn, b) for isbn, b in books.items() if not b["available"]]
    if not borrowed:
        print("No books currently borrowed.")
        return
    print("\nBorrowed books:")
    print(f"{'ISBN':<10} {'Title':<25} {'Author':<18} {'Category'}")
    print("-" * 75)
    for isbn, b in borrowed:
        print(f"{isbn:<10} {b['title']:<25} {b['author']:<18} {b['category']}")


def remove_book(isbn):
    if isbn not in books:
        return f"Error: No book with ISBN {isbn}"
    b = books[isbn]
    if not b["available"]:
        return f"Error: '{b['title']}' is currently borrowed — cannot remove"
    del books[isbn]                                     
    title_index.pop(b["title"].lower(), None)          
    return f"Removed '{b['title']}' ({isbn})"


def menu():
    add_book("978001", "Data Structures", "John Smith",
             "Computer Science")
    add_book("978002", "Clean Code", "Robert Martin",
             "Software Engineering")

    while True:
        print("\n=== Library Management System ===")
        print("1. Add book          2. Search by ISBN")
        print("3. Search by title   4. Borrow book")
        print("5. Return book       6. Available books")
        print("7. Borrowed books    8. Remove book")
        print("0. Exit")
        choice = input("Choose: ").strip()

        if choice == "1":
            isbn = input("ISBN: ").strip()
            title = input("Title: ").strip()
            author = input("Author: ").strip()
            cat = input("Category: ").strip()
            print(add_book(isbn, title, author, cat))

        elif choice == "2":
            show_book(input("ISBN: ").strip())

        elif choice == "3":
            isbn = search_title(input("Title: ").strip())
            if isbn:
                show_book(isbn)
            else:
                print("No book found with that title.")

        elif choice == "4":
            print(borrow(input("ISBN: ").strip()))

        elif choice == "5":
            print(return_book(input("ISBN: ").strip()))

        elif choice == "6":
            available_books()

        elif choice == "7":
            borrowed_books()

        elif choice == "8":
            print(remove_book(input("ISBN: ").strip()))

        elif choice == "0":
            print("Goodbye.")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    menu()

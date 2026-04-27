from utils import books

def add_books():
    books_name = input("Enter books name to add: ").strip().upper()
    books.append(books_name)
    print(f"Book - {books_name} added successfully.")


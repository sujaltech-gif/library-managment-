from utils import books

def show_books():
    if len(books) == 0: print("No Books Available")
    else:
        print("Available Books")
        for _ in books:
            print(_)
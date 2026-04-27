from utils import books, issued_books

def issue_books():
    if len(books)==0: print("No books available.")
    else:
        book_name = input("Enter the books name to issue: ").s1
        if book_name in books:
            books.remove(book_name)
            issued_books.append(book_name)
            print(f"Book - {book_name} issued successfully. ")
        else: print("Book is not available")

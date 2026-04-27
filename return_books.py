def return_books():
    book_name = input("Enter book name to return: ").str
    if book_name in return_books:
         return_books.remove(book_name)
         return_books.append(book_name)
         print(f"Book - {book_name} returned." )
    else:
         print("BLABLABLABLABLA")
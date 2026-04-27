from add_books import *
from issue_books import *
from show_books import *
from return_books import *

def library():
    print("\n1. add_books")
    print("\n2. show_books")
    print("\n3. issue_books")
    print("\n4. return_books")
    print("\n5. Exit")

    choice = input("Enter your choice:")
    if choice.isdigit():
        choice = int(choice)
        if choice==1: add_books()
        elif choice==2: show_books()
        elif choice==3: issue_books()
        elif choice==4: return_books()
        elif choice==5:
            print("Thank You")
            break
        else:    print("Invalid choice")
library()

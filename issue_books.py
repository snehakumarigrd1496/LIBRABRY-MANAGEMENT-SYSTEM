from store import books,issue_books,date_of_issue
from datetime import date
def issue():
    book_name=input("Enter book name:").upper()
    d=int(input("Enter today's Date:"))
    m=int(input("Enter month :"))
    y=int(input("Enter year:"))
    d1=date(y,m,d)
    
    if book_name in books:
        books.remove(book_name)
        date_of_issue.update({book_name:d1})
        print("BE HAPPY !! YOU GOT THE BOOK")
    else:
        ("OPPS , NOT AVAILABLE :(")


from store import books,issue_books,date_of_issue
from datetime import date
def return_book():
    book_name= input("Enter the book name:").upper()
    d=int(input("Enter today's date:"))
    m=int(input("Enter month:"))
    y=int(input("Enter year:"))
    d2=date(y,m,d)

    diff=d2-date_of_issue[book_name]
    days=diff.days

    fine=0
    if days>7:
        fine=(days-7)*10
        print("YOU EXCEED THE DEADLINE,PAY THE FINE",fine)
    else:
        print("YOU HAVE RETURNED THE BOOK ON TIME ")



    if book_name in issue_books:
        issue_books.remove(book_name)
        books.append(book_name)
        print("BOOK RETURNED:)")
    else:
        print("ERORR IN BOOK NAME")
from add_books import add
from show_books import show
from issue_books import issue
from return_book import return_book


def library():
    while True:
        print("1.Add Book")
        print("2.show Book")
        print("3.Issue Book")
        print("4.Return Book")
        print("5.Exit")
        choice=int(input("Enter a no: "))
        
        if choice==1: add()
        elif choice==2: show()
        elif choice==3: issue()
        elif choice==4: return_book()
        elif choice==5: 
            print("THANK YOU:)")
            break
        else:
            print("UHH UHH ERROR!!")

library()
    
from store import books
def show():
    if len(books)==0:
        print("Book not Available :(")
    else:
        for _ in books:
            print(_)
from models import Book, DVD, LibraryItem, Magazine, Member


def main():
    # library items creation
    book = Book("Courage To Be Disliked", 21, "Fumitake Koga and Ichiro Kishimi")
    magazine = Magazine("Vogue", 2, 42)
    dvd = DVD("Ice Age", 3, 98)
    
    # empty list to hold library items
    items = [book, magazine, dvd]
    
    # members creation
    saif = Member("Saif", 101)
    vinkle = Member("Vinkle", 102, max_items=1)

    # display library item descriptions
    print("Library item descriptions:")
    for item in items:
        print(" ", item.describe())

    # display late fees for 3 days
    print("\nLate fees for 3 days:")
    for item in items:
        print(f"  {item.title}: Rs {item.late_fee(3)}")

    # borrowing items
    print("\nBorrowing and error handling:")
    try:
        saif.borrow(book)
        print("Saif borrowed:", book.describe())
    except ValueError as error:
        print("Could not borrow:", error)
        
    # borrowing an already borrowed item
    try:
        vinkle.borrow(book)
    except ValueError as error:
        print("Could not borrow:", error)

    # borrowing more than the allowed limit
    try:
        saif.borrow(magazine)
        saif.borrow(dvd)
        print("Saif's borrowed titles:", ", ".join(saif.borrowed_titles()))
        extra = Book("Extra Reading", 4, "K. Sen")
        saif.borrow(extra)
    except ValueError as error:
        print("Could not borrow:", error)

    # returning items
    print("\nReturning items:")
    try:
        fee = saif.return_item(book, days_late=3)
        print(f"Saif returned {book.title}; late fee: Rs {fee}")
    except ValueError as error:
        print("Could not return:", error)
    try:
        fee = vinkle.return_item(dvd)
        print(f"Vinkle returned {dvd.title}; late fee: Rs {fee}")
    except ValueError as error:
        print("Could not return:", error)

    # checking private availability
    print("\nAvailability and encapsulation:")
    try:
        print(book.__available)
    except AttributeError:
        print("Direct access to book.__available raises AttributeError.")
    print("Book available via is_available():", book.is_available())

    # checking total items created
    print("\nTotal items created:", LibraryItem.total_items)

if __name__ == "__main__":
    main()
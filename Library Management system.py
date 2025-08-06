class Book:
    def __init__(self, title, author, year):
        # Initialize the book's details
        self.title = title
        self.author = author
        self.year = year
        self.checked_out = False  

    def check_out(self):
        # Mark the book as checked out
        if not self.checked_out:
            self.checked_out = True
            print(f'\"{self.title}\" has been checked out.')
        else:
            print(f'\"{self.title}\" is already checked out.')

    def return_book(self): 
        # Mark the book as returned
        if self.checked_out:
            self.checked_out = False
            print(f'\"{self.title}\" has been returned.')
        else:
            print(f'\"{self.title}\" was not checked out.')

    def display_info(self):
       
        status = "Checked Out" if self.checked_out else "Available"
        print("Title:", self.title)
        print("Author:", self.author)
        print("Year:", self.year)
        print("Status:", status)
        print()

def is_book_available(book):
    return not book.checked_out


books = []
for i in range(3):
    print(f"Enter details for book {i + 1}:")
    title = input("Enter title: ")
    author = input("Enter author: ")
    year = int(input("Enter year: "))
    books.append(Book(title, author, year))
    print()

# Displaying all books
print("Book Information:")
for book in books:
    book.display_info()

# Allow user to check out and return books
while True:
    print("Options:")
    print("1. Check out a book")
    print("2. Return a book")
    print("3. Display book information")
    print("4. Exit")
    choice = int(input("Enter your choice: "))

    if choice == 1:
        title = input("Enter the title of the book to check out: ")
        found = False
        for book in books:
            if book.title == title:
                book.check_out()
                found = True
                break
        if not found:
            print("Book not found.")

    elif choice == 2:
        title = input("Enter the title of the book to return: ")
        found = False
        for book in books:
            if book.title == title:
                book.return_book()
                found = True
                break
        if not found:
            print("Book not found.")

    elif choice == 3:
        print("Displaying all books:")
        for book in books:
            book.display_info()

    elif choice == 4:
        print("Exiting the program. Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")




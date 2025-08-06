# Library-Management-System
This is a command-line Python program that simulates a library system using Object-Oriented Programming (OOP). The application allows users to input book details, check out and return books, and view the current status of all books.



---

## ✨ Features

- ✅ Add new books with title, author, and publication year
- 📦 View complete book information including availability
- 🔁 Check out and return books with status tracking
- 📋 Interactive menu system for user operations

---

## 📦 How It Works

### 1. **Book Creation**
- User is prompted to enter details for 3 books (title, author, year)
- These are stored as instances of the `Book` class in a list

### 2. **Menu Options**
The program then enters a loop offering these choices:

| Option | Description |
|--------|-------------|
| `1`    | Check out a book by title |
| `2`    | Return a book by title |
| `3`    | Display all book details |
| `4`    | Exit the program |

All actions update or display the internal status of each book object.


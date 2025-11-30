# Library Management System

A simple command-line library management system built with Python. This system allows you to manage books, members, and track book checkouts and returns.

## Features

- **Book Management**
  - Add books to the library
  - Remove books from the library
  - Search books by title, author, or ISBN
  - List all books with availability status
  - Track multiple copies of the same book

- **Member Management**
  - Add members to the library
  - Remove members from the library
  - List all members
  - View books borrowed by a specific member

- **Book Checkout/Return**
  - Check out books to members
  - Return books from members
  - Automatic tracking of available copies

- **Data Persistence**
  - All data is automatically saved to `library_data.json`
  - Data is loaded automatically when the program starts

## Requirements

- Python 3.6 or higher
- Streamlit (for web UI) - install with `pip install streamlit`

## Installation

1. Clone or download this repository
2. Navigate to the project directory
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Web UI (Recommended)

Run the Streamlit web application:

```bash
streamlit run app.py
```

This will open a web browser with a beautiful, interactive interface.

### Command Line Interface

Run the CLI version:

```bash
python main.py
```

### Menu Options

1. **Add a book** - Add a new book to the library with title, author, ISBN, and number of copies
2. **Remove a book** - Remove a book from the library (only if all copies are returned)
3. **Search books** - Search for books by title, author, or ISBN
4. **List all books** - Display all books in the library with their availability
5. **Add a member** - Register a new member with ID, name, and optional email
6. **Remove a member** - Remove a member (only if they have no borrowed books)
7. **List all members** - Display all registered members
8. **Check out a book** - Check out a book to a member
9. **Return a book** - Return a book from a member
10. **View member's borrowed books** - See all books currently borrowed by a member
11. **Exit** - Exit the program

## Example Usage

```
1. Add a book
   Title: "The Great Gatsby"
   Author: "F. Scott Fitzgerald"
   ISBN: "978-0-7432-7356-5"
   Copies: 3

2. Add a member
   Member ID: "M001"
   Name: "John Doe"
   Email: "john@example.com"

3. Check out a book
   ISBN: "978-0-7432-7356-5"
   Member ID: "M001"
```

## File Structure

```
library management system/
├── book.py          # Book class definition
├── member.py        # Member class definition
├── library.py       # Library class with main functionality
├── main.py          # CLI interface
├── app.py           # Streamlit web UI
├── requirements.txt # Dependencies
├── README.md        # This file
└── library_data.json # Data storage (created automatically)
```

## Data Storage

All library data is stored in `library_data.json` in JSON format. The file is automatically created when you first run the program and is updated every time you make changes (add/remove books or members, checkout/return books).

## Notes

- ISBN is used as the unique identifier for books
- Member ID is used as the unique identifier for members
- Books cannot be removed if copies are still borrowed
- Members cannot be removed if they have borrowed books
- The system tracks available copies automatically

## License

This project is open source and available for educational purposes.


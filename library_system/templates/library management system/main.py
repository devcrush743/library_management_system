"""Main CLI interface for the library management system."""

from library import Library


def print_menu():
    """Print the main menu."""
    print("\n" + "="*50)
    print("LIBRARY MANAGEMENT SYSTEM")
    print("="*50)
    print("1. Add a book")
    print("2. Remove a book")
    print("3. Search books")
    print("4. List all books")
    print("5. Add a member")
    print("6. Remove a member")
    print("7. List all members")
    print("8. Check out a book")
    print("9. Return a book")
    print("10. View member's borrowed books")
    print("11. Exit")
    print("="*50)


def add_book(library: Library):
    """Add a book to the library."""
    print("\n--- Add Book ---")
    title = input("Enter book title: ").strip()
    author = input("Enter author name: ").strip()
    isbn = input("Enter ISBN: ").strip()
    
    try:
        copies = int(input("Enter number of copies (default: 1): ").strip() or "1")
    except ValueError:
        copies = 1
    
    library.add_book(title, author, isbn, copies)


def remove_book(library: Library):
    """Remove a book from the library."""
    print("\n--- Remove Book ---")
    isbn = input("Enter ISBN of the book to remove: ").strip()
    library.remove_book(isbn)


def search_books(library: Library):
    """Search for books."""
    print("\n--- Search Books ---")
    query = input("Enter search query (title, author, or ISBN): ").strip()
    results = library.search_books(query)
    
    if results:
        print(f"\nFound {len(results)} book(s):")
        for i, book in enumerate(results, 1):
            print(f"{i}. {book}")
    else:
        print("No books found.")


def list_all_books(library: Library):
    """List all books in the library."""
    print("\n--- All Books ---")
    books = library.list_all_books()
    
    if books:
        print(f"\nTotal books: {len(books)}")
        for i, book in enumerate(books, 1):
            print(f"{i}. {book}")
    else:
        print("No books in the library.")


def add_member(library: Library):
    """Add a member to the library."""
    print("\n--- Add Member ---")
    member_id = input("Enter member ID: ").strip()
    name = input("Enter member name: ").strip()
    email = input("Enter member email (optional): ").strip()
    library.add_member(member_id, name, email)


def remove_member(library: Library):
    """Remove a member from the library."""
    print("\n--- Remove Member ---")
    member_id = input("Enter member ID to remove: ").strip()
    library.remove_member(member_id)


def list_all_members(library: Library):
    """List all members."""
    print("\n--- All Members ---")
    members = library.list_all_members()
    
    if members:
        print(f"\nTotal members: {len(members)}")
        for i, member in enumerate(members, 1):
            print(f"{i}. {member}")
    else:
        print("No members registered.")


def checkout_book(library: Library):
    """Check out a book to a member."""
    print("\n--- Check Out Book ---")
    isbn = input("Enter ISBN of the book: ").strip()
    member_id = input("Enter member ID: ").strip()
    library.checkout_book(isbn, member_id)


def return_book(library: Library):
    """Return a book from a member."""
    print("\n--- Return Book ---")
    isbn = input("Enter ISBN of the book: ").strip()
    member_id = input("Enter member ID: ").strip()
    library.return_book(isbn, member_id)


def view_member_books(library: Library):
    """View books borrowed by a member."""
    print("\n--- Member's Borrowed Books ---")
    member_id = input("Enter member ID: ").strip()
    books = library.get_member_books(member_id)
    
    if books:
        member = library.members.get(member_id)
        if member:
            print(f"\nBooks borrowed by {member.name}:")
            for i, book in enumerate(books, 1):
                print(f"{i}. {book}")
        else:
            print(f"Member {member_id} not found.")
    else:
        print(f"No books borrowed by member {member_id}.")


def main():
    """Main function to run the library management system."""
    library = Library()
    
    print("Welcome to the Library Management System!")
    print("Data will be automatically saved to 'library_data.json'")
    
    while True:
        print_menu()
        choice = input("\nEnter your choice (1-11): ").strip()
        
        try:
            if choice == "1":
                add_book(library)
            elif choice == "2":
                remove_book(library)
            elif choice == "3":
                search_books(library)
            elif choice == "4":
                list_all_books(library)
            elif choice == "5":
                add_member(library)
            elif choice == "6":
                remove_member(library)
            elif choice == "7":
                list_all_members(library)
            elif choice == "8":
                checkout_book(library)
            elif choice == "9":
                return_book(library)
            elif choice == "10":
                view_member_books(library)
            elif choice == "11":
                print("\nThank you for using the Library Management System!")
                print("Goodbye!")
                break
            else:
                print("Invalid choice. Please enter a number between 1 and 11.")
        except KeyboardInterrupt:
            print("\n\nOperation cancelled.")
        except Exception as e:
            print(f"\nAn error occurred: {e}")


if __name__ == "__main__":
    main()


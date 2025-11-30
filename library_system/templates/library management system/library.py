"""Library class for library management system."""

import json
import os
from typing import Dict, List, Optional
from book import Book
from member import Member


class Library:
    """Main library management class."""
    
    def __init__(self, data_file: str = "library_data.json"):
        """
        Initialize the library.
        
        Args:
            data_file: Path to JSON file for data persistence
        """
        self.books: Dict[str, Book] = {}  # {isbn: Book}
        self.members: Dict[str, Member] = {}  # {member_id: Member}
        self.data_file = data_file
        self.load_data()
    
    def add_book(self, title: str, author: str, isbn: str, copies: int = 1) -> bool:
        """
        Add a book to the library.
        
        Args:
            title: Title of the book
            author: Author of the book
            isbn: ISBN number
            copies: Number of copies
            
        Returns:
            True if added successfully, False if ISBN already exists
        """
        if isbn in self.books:
            print(f"Book with ISBN {isbn} already exists. Use update_book to modify.")
            return False
        
        self.books[isbn] = Book(title, author, isbn, copies)
        self.save_data()
        print(f"Book '{title}' added successfully.")
        return True
    
    def remove_book(self, isbn: str) -> bool:
        """
        Remove a book from the library.
        
        Args:
            isbn: ISBN of the book to remove
            
        Returns:
            True if removed successfully, False otherwise
        """
        if isbn not in self.books:
            print(f"Book with ISBN {isbn} not found.")
            return False
        
        book = self.books[isbn]
        if book.available_copies < book.total_copies:
            print(f"Cannot remove book. {book.total_copies - book.available_copies} copies are still borrowed.")
            return False
        
        del self.books[isbn]
        self.save_data()
        print(f"Book with ISBN {isbn} removed successfully.")
        return True
    
    def search_books(self, query: str) -> List[Book]:
        """
        Search for books by title, author, or ISBN.
        
        Args:
            query: Search query
            
        Returns:
            List of matching books
        """
        query_lower = query.lower()
        results = []
        
        for book in self.books.values():
            if (query_lower in book.title.lower() or 
                query_lower in book.author.lower() or 
                query_lower in book.isbn.lower()):
                results.append(book)
        
        return results
    
    def get_book(self, isbn: str) -> Optional[Book]:
        """
        Get a book by ISBN.
        
        Args:
            isbn: ISBN of the book
            
        Returns:
            Book object if found, None otherwise
        """
        return self.books.get(isbn)
    
    def add_member(self, member_id: str, name: str, email: str = "") -> bool:
        """
        Add a member to the library.
        
        Args:
            member_id: Unique member ID
            name: Member name
            email: Member email
            
        Returns:
            True if added successfully, False if member_id already exists
        """
        if member_id in self.members:
            print(f"Member with ID {member_id} already exists.")
            return False
        
        self.members[member_id] = Member(member_id, name, email)
        self.save_data()
        print(f"Member {name} added successfully.")
        return True
    
    def remove_member(self, member_id: str) -> bool:
        """
        Remove a member from the library.
        
        Args:
            member_id: ID of the member to remove
            
        Returns:
            True if removed successfully, False otherwise
        """
        if member_id not in self.members:
            print(f"Member with ID {member_id} not found.")
            return False
        
        member = self.members[member_id]
        if member.borrowed_books:
            print(f"Cannot remove member. {len(member.borrowed_books)} books still borrowed.")
            return False
        
        del self.members[member_id]
        self.save_data()
        print(f"Member {member_id} removed successfully.")
        return True
    
    def checkout_book(self, isbn: str, member_id: str) -> bool:
        """
        Check out a book to a member.
        
        Args:
            isbn: ISBN of the book
            member_id: ID of the member
            
        Returns:
            True if checkout successful, False otherwise
        """
        if isbn not in self.books:
            print(f"Book with ISBN {isbn} not found.")
            return False
        
        if member_id not in self.members:
            print(f"Member with ID {member_id} not found.")
            return False
        
        book = self.books[isbn]
        if book.checkout(member_id):
            self.members[member_id].borrow_book(isbn)
            self.save_data()
            print(f"Book '{book.title}' checked out to {self.members[member_id].name}.")
            return True
        return False
    
    def return_book(self, isbn: str, member_id: str) -> bool:
        """
        Return a book from a member.
        
        Args:
            isbn: ISBN of the book
            member_id: ID of the member
            
        Returns:
            True if return successful, False otherwise
        """
        if isbn not in self.books:
            print(f"Book with ISBN {isbn} not found.")
            return False
        
        if member_id not in self.members:
            print(f"Member with ID {member_id} not found.")
            return False
        
        book = self.books[isbn]
        if book.return_book(member_id):
            self.members[member_id].return_book(isbn)
            self.save_data()
            print(f"Book '{book.title}' returned by {self.members[member_id].name}.")
            return True
        return False
    
    def list_all_books(self) -> List[Book]:
        """Return a list of all books in the library."""
        return list(self.books.values())
    
    def list_all_members(self) -> List[Member]:
        """Return a list of all members."""
        return list(self.members.values())
    
    def get_member_books(self, member_id: str) -> List[Book]:
        """
        Get all books borrowed by a member.
        
        Args:
            member_id: ID of the member
            
        Returns:
            List of books borrowed by the member
        """
        if member_id not in self.members:
            return []
        
        member = self.members[member_id]
        books = []
        for isbn in member.borrowed_books:
            if isbn in self.books:
                books.append(self.books[isbn])
        return books
    
    def save_data(self):
        """Save library data to JSON file."""
        data = {
            'books': {isbn: book.to_dict() for isbn, book in self.books.items()},
            'members': {mid: member.to_dict() for mid, member in self.members.items()}
        }
        
        try:
            with open(self.data_file, 'w') as f:
                json.dump(data, f, indent=2)
        except Exception as e:
            print(f"Error saving data: {e}")
    
    def load_data(self):
        """Load library data from JSON file."""
        if not os.path.exists(self.data_file):
            return
        
        try:
            with open(self.data_file, 'r') as f:
                data = json.load(f)
            
            # Load books
            for isbn, book_data in data.get('books', {}).items():
                self.books[isbn] = Book.from_dict(book_data)
            
            # Load members
            for mid, member_data in data.get('members', {}).items():
                self.members[mid] = Member.from_dict(member_data)
        except Exception as e:
            print(f"Error loading data: {e}")


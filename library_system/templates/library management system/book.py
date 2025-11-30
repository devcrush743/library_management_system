"""Book class for library management system."""

from datetime import datetime
from typing import Optional


class Book:
    """Represents a book in the library."""
    
    def __init__(self, title: str, author: str, isbn: str, copies: int = 1):
        """
        Initialize a book.
        
        Args:
            title: Title of the book
            author: Author of the book
            isbn: ISBN number (unique identifier)
            copies: Number of copies available
        """
        self.title = title
        self.author = author
        self.isbn = isbn
        self.total_copies = copies
        self.available_copies = copies
        self.borrowed_by = {}  # {member_id: checkout_date}
    
    def checkout(self, member_id: str) -> bool:
        """
        Check out a copy of the book to a member.
        
        Args:
            member_id: ID of the member borrowing the book
            
        Returns:
            True if checkout successful, False otherwise
        """
        if self.available_copies > 0:
            if member_id not in self.borrowed_by:
                self.borrowed_by[member_id] = datetime.now().isoformat()
                self.available_copies -= 1
                return True
            else:
                print(f"Member {member_id} already has this book checked out.")
                return False
        else:
            print(f"No available copies of '{self.title}'")
            return False
    
    def return_book(self, member_id: str) -> bool:
        """
        Return a copy of the book from a member.
        
        Args:
            member_id: ID of the member returning the book
            
        Returns:
            True if return successful, False otherwise
        """
        if member_id in self.borrowed_by:
            del self.borrowed_by[member_id]
            self.available_copies += 1
            return True
        else:
            print(f"Member {member_id} does not have this book checked out.")
            return False
    
    def to_dict(self) -> dict:
        """Convert book to dictionary for JSON serialization."""
        return {
            'title': self.title,
            'author': self.author,
            'isbn': self.isbn,
            'total_copies': self.total_copies,
            'available_copies': self.available_copies,
            'borrowed_by': self.borrowed_by
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Book':
        """Create a Book instance from a dictionary."""
        book = cls(
            title=data['title'],
            author=data['author'],
            isbn=data['isbn'],
            copies=data['total_copies']
        )
        book.available_copies = data['available_copies']
        book.borrowed_by = data.get('borrowed_by', {})
        return book
    
    def __str__(self) -> str:
        """String representation of the book."""
        status = "Available" if self.available_copies > 0 else "Unavailable"
        return f"'{self.title}' by {self.author} (ISBN: {self.isbn}) - {status} ({self.available_copies}/{self.total_copies} copies)"
    
    def __repr__(self) -> str:
        """Representation of the book."""
        return f"Book(title='{self.title}', author='{self.author}', isbn='{self.isbn}')"


"""Member class for library management system."""

from typing import List, Set


class Member:
    """Represents a library member."""
    
    def __init__(self, member_id: str, name: str, email: str = ""):
        """
        Initialize a member.
        
        Args:
            member_id: Unique identifier for the member
            name: Name of the member
            email: Email address of the member
        """
        self.member_id = member_id
        self.name = name
        self.email = email
        self.borrowed_books: Set[str] = set()  # Set of ISBNs
    
    def borrow_book(self, isbn: str) -> bool:
        """
        Add a book to member's borrowed list.
        
        Args:
            isbn: ISBN of the book being borrowed
            
        Returns:
            True if successful
        """
        self.borrowed_books.add(isbn)
        return True
    
    def return_book(self, isbn: str) -> bool:
        """
        Remove a book from member's borrowed list.
        
        Args:
            isbn: ISBN of the book being returned
            
        Returns:
            True if successful, False if book not in list
        """
        if isbn in self.borrowed_books:
            self.borrowed_books.remove(isbn)
            return True
        return False
    
    def to_dict(self) -> dict:
        """Convert member to dictionary for JSON serialization."""
        return {
            'member_id': self.member_id,
            'name': self.name,
            'email': self.email,
            'borrowed_books': list(self.borrowed_books)
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Member':
        """Create a Member instance from a dictionary."""
        member = cls(
            member_id=data['member_id'],
            name=data['name'],
            email=data.get('email', '')
        )
        member.borrowed_books = set(data.get('borrowed_books', []))
        return member
    
    def __str__(self) -> str:
        """String representation of the member."""
        return f"Member {self.member_id}: {self.name} ({len(self.borrowed_books)} books borrowed)"
    
    def __repr__(self) -> str:
        """Representation of the member."""
        return f"Member(member_id='{self.member_id}', name='{self.name}')"


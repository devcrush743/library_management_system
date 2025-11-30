"""Streamlit web UI for Library Management System."""

import streamlit as st
from library import Library

# Page configuration
st.set_page_config(
    page_title="Library Management System",
    page_icon="📚",
    layout="wide"
)

# Initialize session state for library instance
if 'library' not in st.session_state:
    st.session_state.library = Library()

# Custom CSS for better styling
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
    }
    </style>
""", unsafe_allow_html=True)

# Header
st.markdown('<p class="main-header">📚 Library Management System</p>', unsafe_allow_html=True)

# Sidebar for navigation
st.sidebar.title("Navigation")
page = st.sidebar.radio(
    "Choose a page:",
    ["Dashboard", "Books", "Members", "Checkout/Return", "Search"]
)

library = st.session_state.library

# Dashboard Page
if page == "Dashboard":
    st.header("📊 Dashboard")
    
    # Statistics
    col1, col2, col3, col4 = st.columns(4)
    
    total_books = len(library.list_all_books())
    total_members = len(library.list_all_members())
    total_borrowed = sum(1 for book in library.list_all_books() 
                        for member_id in book.borrowed_by.keys())
    available_books = sum(book.available_copies for book in library.list_all_books())
    
    with col1:
        st.metric("Total Books", total_books)
    with col2:
        st.metric("Total Members", total_members)
    with col3:
        st.metric("Books Borrowed", total_borrowed)
    with col4:
        st.metric("Available Copies", available_books)
    
    st.divider()
    
    # Recent activity (showing all books and members)
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📖 All Books")
        books = library.list_all_books()
        if books:
            for book in books:
                status_color = "🟢" if book.available_copies > 0 else "🔴"
                st.write(f"{status_color} **{book.title}** by {book.author}")
                st.caption(f"ISBN: {book.isbn} | Available: {book.available_copies}/{book.total_copies}")
        else:
            st.info("No books in the library yet.")
    
    with col2:
        st.subheader("👥 All Members")
        members = library.list_all_members()
        if members:
            for member in members:
                st.write(f"**{member.name}** (ID: {member.member_id})")
                st.caption(f"Borrowed: {len(member.borrowed_books)} books")
        else:
            st.info("No members registered yet.")

# Books Page
elif page == "Books":
    st.header("📖 Book Management")
    
    tab1, tab2, tab3 = st.tabs(["Add Book", "Remove Book", "All Books"])
    
    with tab1:
        st.subheader("Add a New Book")
        with st.form("add_book_form"):
            title = st.text_input("Book Title *", placeholder="Enter book title")
            author = st.text_input("Author *", placeholder="Enter author name")
            isbn = st.text_input("ISBN *", placeholder="Enter ISBN number")
            copies = st.number_input("Number of Copies", min_value=1, value=1, step=1)
            
            submitted = st.form_submit_button("Add Book", type="primary")
            if submitted:
                if title and author and isbn:
                    if library.add_book(title, author, isbn, copies):
                        st.success(f"✅ Book '{title}' added successfully!")
                        st.rerun()
                else:
                    st.error("Please fill in all required fields (marked with *)")
    
    with tab2:
        st.subheader("Remove a Book")
        books = library.list_all_books()
        if books:
            book_options = {f"{book.title} (ISBN: {book.isbn})": book.isbn 
                          for book in books}
            selected_book = st.selectbox("Select a book to remove:", list(book_options.keys()))
            
            if st.button("Remove Book", type="primary"):
                isbn = book_options[selected_book]
                if library.remove_book(isbn):
                    st.success("✅ Book removed successfully!")
                    st.rerun()
        else:
            st.info("No books to remove.")
    
    with tab3:
        st.subheader("All Books in Library")
        books = library.list_all_books()
        if books:
            for i, book in enumerate(books, 1):
                with st.expander(f"{i}. {book.title} by {book.author}"):
                    col1, col2 = st.columns(2)
                    with col1:
                        st.write(f"**ISBN:** {book.isbn}")
                        st.write(f"**Author:** {book.author}")
                    with col2:
                        status = "Available" if book.available_copies > 0 else "Unavailable"
                        st.write(f"**Status:** {status}")
                        st.write(f"**Copies:** {book.available_copies}/{book.total_copies}")
                    
                    if book.borrowed_by:
                        st.write("**Currently borrowed by:**")
                        for member_id, date in book.borrowed_by.items():
                            member = library.members.get(member_id)
                            member_name = member.name if member else member_id
                            st.caption(f"  - {member_name} (ID: {member_id})")
        else:
            st.info("No books in the library yet. Add some books to get started!")

# Members Page
elif page == "Members":
    st.header("👥 Member Management")
    
    tab1, tab2, tab3 = st.tabs(["Add Member", "Remove Member", "All Members"])
    
    with tab1:
        st.subheader("Add a New Member")
        with st.form("add_member_form"):
            member_id = st.text_input("Member ID *", placeholder="Enter unique member ID")
            name = st.text_input("Member Name *", placeholder="Enter member name")
            email = st.text_input("Email", placeholder="Enter email (optional)")
            
            submitted = st.form_submit_button("Add Member", type="primary")
            if submitted:
                if member_id and name:
                    if library.add_member(member_id, name, email):
                        st.success(f"✅ Member '{name}' added successfully!")
                        st.rerun()
                else:
                    st.error("Please fill in all required fields (marked with *)")
    
    with tab2:
        st.subheader("Remove a Member")
        members = library.list_all_members()
        if members:
            member_options = {f"{member.name} (ID: {member.member_id})": member.member_id 
                            for member in members}
            selected_member = st.selectbox("Select a member to remove:", list(member_options.keys()))
            
            if st.button("Remove Member", type="primary"):
                member_id = member_options[selected_member]
                if library.remove_member(member_id):
                    st.success("✅ Member removed successfully!")
                    st.rerun()
        else:
            st.info("No members to remove.")
    
    with tab3:
        st.subheader("All Members")
        members = library.list_all_members()
        if members:
            for i, member in enumerate(members, 1):
                with st.expander(f"{i}. {member.name} (ID: {member.member_id})"):
                    st.write(f"**Email:** {member.email if member.email else 'Not provided'}")
                    st.write(f"**Books Borrowed:** {len(member.borrowed_books)}")
                    
                    if member.borrowed_books:
                        st.write("**Currently borrowing:**")
                        for isbn in member.borrowed_books:
                            book = library.get_book(isbn)
                            if book:
                                st.caption(f"  - {book.title} (ISBN: {isbn})")
        else:
            st.info("No members registered yet. Add some members to get started!")

# Checkout/Return Page
elif page == "Checkout/Return":
    st.header("📤 Checkout / Return Books")
    
    tab1, tab2 = st.tabs(["Checkout Book", "Return Book"])
    
    with tab1:
        st.subheader("Checkout a Book")
        books = library.list_all_books()
        members = library.list_all_members()
        
        if books and members:
            # Filter available books
            available_books = [book for book in books if book.available_copies > 0]
            
            if available_books:
                book_options = {f"{book.title} by {book.author} (Available: {book.available_copies})": book.isbn 
                              for book in available_books}
                member_options = {f"{member.name} (ID: {member.member_id})": member.member_id 
                                for member in members}
                
                selected_book = st.selectbox("Select a book to checkout:", list(book_options.keys()))
                selected_member = st.selectbox("Select a member:", list(member_options.keys()))
                
                if st.button("Checkout Book", type="primary"):
                    isbn = book_options[selected_book]
                    member_id = member_options[selected_member]
                    if library.checkout_book(isbn, member_id):
                        st.success("✅ Book checked out successfully!")
                        st.rerun()
            else:
                st.warning("No books available for checkout.")
            
            if not books:
                st.info("No books in the library. Add books first.")
            if not members:
                st.info("No members registered. Add members first.")
        else:
            if not books:
                st.info("No books in the library. Add books first.")
            if not members:
                st.info("No members registered. Add members first.")
    
    with tab2:
        st.subheader("Return a Book")
        members = library.list_all_members()
        
        if members:
            # Find members with borrowed books
            members_with_books = [m for m in members if m.borrowed_books]
            
            if members_with_books:
                member_options = {f"{member.name} (ID: {member.member_id})": member.member_id 
                                for member in members_with_books}
                selected_member = st.selectbox("Select a member:", list(member_options.keys()))
                
                member_id = member_options[selected_member]
                member = library.members[member_id]
                
                if member.borrowed_books:
                    book_options = {}
                    for isbn in member.borrowed_books:
                        book = library.get_book(isbn)
                        if book:
                            book_options[f"{book.title} by {book.author}"] = isbn
                    
                    selected_book = st.selectbox("Select a book to return:", list(book_options.keys()))
                    
                    if st.button("Return Book", type="primary"):
                        isbn = book_options[selected_book]
                        if library.return_book(isbn, member_id):
                            st.success("✅ Book returned successfully!")
                            st.rerun()
            else:
                st.info("No books are currently borrowed.")
        else:
            st.info("No members registered yet.")

# Search Page
elif page == "Search":
    st.header("🔍 Search Books")
    
    search_query = st.text_input("Enter search term (title, author, or ISBN):", 
                                placeholder="Type to search...")
    
    if search_query:
        results = library.search_books(search_query)
        
        if results:
            st.success(f"Found {len(results)} book(s):")
            for i, book in enumerate(results, 1):
                with st.expander(f"{i}. {book.title} by {book.author}"):
                    col1, col2 = st.columns(2)
                    with col1:
                        st.write(f"**ISBN:** {book.isbn}")
                        st.write(f"**Author:** {book.author}")
                    with col2:
                        status = "Available" if book.available_copies > 0 else "Unavailable"
                        st.write(f"**Status:** {status}")
                        st.write(f"**Copies:** {book.available_copies}/{book.total_copies}")
        else:
            st.info("No books found matching your search.")
    else:
        st.info("Enter a search term to find books.")

# Footer
st.divider()
st.caption("💾 All data is automatically saved to 'library_data.json'")


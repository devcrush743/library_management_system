# Library Management System

A comprehensive Flask-based web application for managing library operations including books, students, transactions, and fine calculations.

## Features

### ✅ Book Management
- **Add Books**: Add new books with title, author, ISBN, copies, and category
- **Edit Books**: Update book information and manage copy counts
- **Delete Books**: Remove books (with validation for active issues)
- **Search Books**: Live search by title, author, or ISBN
- **Availability Tracking**: Real-time tracking of available vs. total copies

### ✅ Student Management
- **Add Students**: Register new students with name, email, student ID, and phone
- **Edit Students**: Update student information
- **Delete Students**: Remove students (with validation for active issues)
- **Search Students**: Search by name, email, or student ID
- **Student Dashboard**: View individual student's issued books and fines

### ✅ Issue & Return System
- **Issue Books**: Issue books to students with automatic due date calculation (14 days)
- **Return Books**: Return books with automatic fine calculation
- **Availability Check**: Prevents issuing unavailable books
- **Duplicate Prevention**: Prevents issuing the same book to the same student twice

### ✅ Fine Calculation
- **Automatic Calculation**: Calculates fines based on late returns
- **Rate**: ₹5 per day for overdue books
- **Real-time Display**: Shows current fines on student dashboard
- **Fine Tracking**: Records fines in transaction history

### ✅ Live Search
- **Global Search**: Press `Ctrl+K` (or `Cmd+K` on Mac) to open search
- **Real-time Results**: Instant search results as you type
- **Books & Students**: Search across both books and students
- **Quick Navigation**: Click results to navigate directly

### ✅ Transaction History & Logs
- **Complete History**: View all book issues and returns
- **Filter by Status**: Filter by issued/returned status
- **Search History**: Search transactions by book title, student name, or student ID
- **Return from History**: Return books directly from history page
- **Fine Display**: View fines for each transaction

### ✅ Dashboards
- **Admin Dashboard**: 
  - Statistics overview (total books, students, issued books, available books, overdue books)
  - Recent transactions table
  - Quick action buttons
- **Student Dashboard**:
  - Student information display
  - List of currently issued books
  - Real-time fine calculation
  - Overdue status indicators

### ✅ Responsive UI
- **Tailwind CSS**: Modern, responsive design
- **Mobile-Friendly**: Works on all device sizes
- **Beautiful Interface**: Clean and intuitive user experience
- **Flash Messages**: Success, error, and warning notifications

## Technology Stack

- **Backend**: Flask (Python web framework)
- **Database**: SQLite with SQLAlchemy ORM
- **Frontend**: HTML5, Tailwind CSS (via CDN)
- **JavaScript**: Vanilla JS for live search functionality

## Installation

1. **Clone or navigate to the project directory**:
   ```bash
   cd library_system
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**:
   ```bash
   python app.py
   ```

4. **Access the application**:
   Open your browser and navigate to `http://localhost:5000`

## Database

The application uses SQLite database (`library.db`) which is automatically created on first run. The database includes three main tables:

- **Book**: Stores book information (title, author, ISBN, copies, etc.)
- **Student**: Stores student information (name, email, student ID, etc.)
- **Transaction**: Stores issue/return records with dates and fines

## Usage Guide

### Adding a Book
1. Navigate to **Books** → Click **+ Add Book**
2. Fill in book details (Title, Author, ISBN, Total Copies, Category)
3. Click **Add Book**

### Adding a Student
1. Navigate to **Students** → Click **+ Add Student**
2. Fill in student details (Name, Student ID, Email, Phone)
3. Click **Add Student**

### Issuing a Book
1. Navigate to **Issue Book**
2. Select a book from the dropdown (only available books shown)
3. Select a student
4. Click **Issue Book**
5. Book is issued for 14 days automatically

### Returning a Book
1. Navigate to **History** or **Admin Dashboard**
2. Find the transaction for the book to return
3. Click **Return** button
4. Fine is automatically calculated if overdue

### Using Live Search
1. Press `Ctrl+K` (or `Cmd+K` on Mac) anywhere in the application
2. Type to search for books or students
3. Click on a result to navigate
4. Press `Escape` to close

### Viewing Student Dashboard
1. Navigate to **Students**
2. Click **View** next to a student
3. See all their issued books and current fines

## Configuration

You can modify these constants in `app.py`:

- `DAYS_ALLOWED`: Number of days books can be issued (default: 14)
- `FINE_PER_DAY`: Fine amount per day for late returns (default: ₹5.0)

## Project Structure

```
library_system/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── library.db            # SQLite database (created automatically)
├── README.md             # This file
└── templates/
    ├── base.html         # Base template with navigation
    ├── index.html       # Homepage
    ├── admin_dashboard.html  # Admin dashboard
    ├── student_dashboard.html # Student dashboard
    ├── books.html       # Books list
    ├── add_book.html    # Add book form
    ├── edit_book.html   # Edit book form
    ├── students.html    # Students list
    ├── add_student.html # Add student form
    ├── edit_student.html # Edit student form
    ├── issue_book.html  # Issue book form
    └── history.html     # Transaction history
```

## Features in Detail

### Fine Calculation Logic
- Fine is calculated only when a book is returned
- Formula: `(Return Date - Due Date) × ₹5 per day`
- Only applies if return date is after due date
- Fine is stored in the transaction record

### Availability Tracking
- When a book is issued, `available_copies` decreases by 1
- When a book is returned, `available_copies` increases by 1
- Books with 0 available copies cannot be issued
- When editing total copies, available copies adjust automatically

### Search Functionality
- **Books Page**: Search by title, author, or ISBN
- **Students Page**: Search by name, email, or student ID
- **History Page**: Search by book title, student name, or student ID
- **Live Search**: Global search across books and students (Ctrl+K)

## Security Notes

- Change the `SECRET_KEY` in `app.py` for production use
- Consider adding authentication/authorization for production
- Validate and sanitize all user inputs in production
- Use environment variables for sensitive configuration

## Future Enhancements

Potential features to add:
- User authentication and role-based access
- Email notifications for due dates
- Book reservations
- Advanced reporting and analytics
- Export functionality (CSV, PDF)
- Barcode scanning support
- Multi-library support
- Book reviews and ratings

## License

This project is open source and available for educational purposes.

## Support

For issues or questions, please check the code comments or create an issue in the repository.

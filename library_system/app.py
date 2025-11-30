from flask import Flask, render_template, request, redirect, url_for, jsonify, flash
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, timedelta
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///library.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Database Models
class Book(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    author = db.Column(db.String(200), nullable=False)
    isbn = db.Column(db.String(50), unique=True, nullable=False)
    total_copies = db.Column(db.Integer, default=1)
    available_copies = db.Column(db.Integer, default=1)
    category = db.Column(db.String(100))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Book {self.title}>'

class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    email = db.Column(db.String(200), unique=True, nullable=False)
    student_id = db.Column(db.String(50), unique=True, nullable=False)
    phone = db.Column(db.String(20))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Student {self.name}>'

class Transaction(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    book_id = db.Column(db.Integer, db.ForeignKey('book.id'), nullable=False)
    student_id = db.Column(db.Integer, db.ForeignKey('student.id'), nullable=False)
    issue_date = db.Column(db.DateTime, default=datetime.utcnow)
    return_date = db.Column(db.DateTime, nullable=True)
    due_date = db.Column(db.DateTime, nullable=False)
    fine_amount = db.Column(db.Float, default=0.0)
    status = db.Column(db.String(20), default='issued')  # issued, returned
    
    book = db.relationship('Book', backref='transactions')
    student = db.relationship('Student', backref='transactions')
    
    def __repr__(self):
        return f'<Transaction {self.id}>'

# Initialize database
with app.app_context():
    db.create_all()

# Constants
DAYS_ALLOWED = 14  # Days allowed for book issue
FINE_PER_DAY = 5.0  # Fine amount per day

# Helper Functions
def calculate_fine(due_date, return_date=None):
    """Calculate fine for late returns"""
    if return_date is None:
        return_date = datetime.utcnow()
    
    if return_date > due_date:
        days_late = (return_date - due_date).days
        return days_late * FINE_PER_DAY
    return 0.0

# Routes
@app.route('/')
def home():
    return redirect(url_for('admin_dashboard'))

@app.route('/admin')
def admin_dashboard():
    total_books = Book.query.count()
    total_students = Student.query.count()
    issued_books = Transaction.query.filter_by(status='issued').count()
    available_books = sum(book.available_copies for book in Book.query.all())
    overdue_books = Transaction.query.filter(
        Transaction.status == 'issued',
        Transaction.due_date < datetime.utcnow()
    ).count()
    
    recent_transactions = Transaction.query.order_by(Transaction.issue_date.desc()).limit(10).all()
    now = datetime.utcnow()
    
    return render_template('admin_dashboard.html',
                         total_books=total_books,
                         total_students=total_students,
                         issued_books=issued_books,
                         available_books=available_books,
                         overdue_books=overdue_books,
                         recent_transactions=recent_transactions,
                         now=now)

@app.route('/student/<int:student_id>')
def student_dashboard(student_id):
    student = Student.query.get_or_404(student_id)
    issued_books = Transaction.query.filter_by(
        student_id=student_id,
        status='issued'
    ).all()
    
    now = datetime.utcnow()
    # Calculate fines for each issued book
    for transaction in issued_books:
        if now > transaction.due_date:
            transaction.current_fine = calculate_fine(transaction.due_date)
        else:
            transaction.current_fine = 0.0
    
    return render_template('student_dashboard.html', student=student, issued_books=issued_books, now=now)

# Book Management Routes
@app.route('/books')
def books():
    search = request.args.get('search', '')
    if search:
        books = Book.query.filter(
            db.or_(
                Book.title.contains(search),
                Book.author.contains(search),
                Book.isbn.contains(search)
            )
        ).all()
    else:
        books = Book.query.all()
    return render_template('books.html', books=books, search=search)

@app.route('/books/add', methods=['GET', 'POST'])
def add_book():
    if request.method == 'POST':
        book = Book(
            title=request.form['title'],
            author=request.form['author'],
            isbn=request.form['isbn'],
            total_copies=int(request.form['total_copies']),
            available_copies=int(request.form['total_copies']),
            category=request.form.get('category', '')
        )
        try:
            db.session.add(book)
            db.session.commit()
            flash('Book added successfully!', 'success')
            return redirect(url_for('books'))
        except Exception as e:
            db.session.rollback()
            flash('Error adding book. ISBN might already exist.', 'error')
    return render_template('add_book.html')

@app.route('/books/edit/<int:book_id>', methods=['GET', 'POST'])
def edit_book(book_id):
    book = Book.query.get_or_404(book_id)
    if request.method == 'POST':
        book.title = request.form['title']
        book.author = request.form['author']
        book.isbn = request.form['isbn']
        old_total = book.total_copies
        book.total_copies = int(request.form['total_copies'])
        # Adjust available copies
        difference = book.total_copies - old_total
        book.available_copies = max(0, book.available_copies + difference)
        book.category = request.form.get('category', '')
        
        try:
            db.session.commit()
            flash('Book updated successfully!', 'success')
            return redirect(url_for('books'))
        except Exception as e:
            db.session.rollback()
            flash('Error updating book.', 'error')
    return render_template('edit_book.html', book=book)

@app.route('/books/delete/<int:book_id>', methods=['POST'])
def delete_book(book_id):
    book = Book.query.get_or_404(book_id)
    # Check if book is currently issued
    active_transactions = Transaction.query.filter_by(
        book_id=book_id,
        status='issued'
    ).count()
    
    if active_transactions > 0:
        flash('Cannot delete book. It is currently issued to students.', 'error')
        return redirect(url_for('books'))
    
    try:
        db.session.delete(book)
        db.session.commit()
        flash('Book deleted successfully!', 'success')
    except Exception as e:
        db.session.rollback()
        flash('Error deleting book.', 'error')
    return redirect(url_for('books'))

# Student Management Routes
@app.route('/students')
def students():
    search = request.args.get('search', '')
    if search:
        students = Student.query.filter(
            db.or_(
                Student.name.contains(search),
                Student.email.contains(search),
                Student.student_id.contains(search)
            )
        ).all()
    else:
        students = Student.query.all()
    return render_template('students.html', students=students, search=search)

@app.route('/students/add', methods=['GET', 'POST'])
def add_student():
    if request.method == 'POST':
        student = Student(
            name=request.form['name'],
            email=request.form['email'],
            student_id=request.form['student_id'],
            phone=request.form.get('phone', '')
        )
        try:
            db.session.add(student)
            db.session.commit()
            flash('Student added successfully!', 'success')
            return redirect(url_for('students'))
        except Exception as e:
            db.session.rollback()
            flash('Error adding student. Email or Student ID might already exist.', 'error')
    return render_template('add_student.html')

@app.route('/students/edit/<int:student_id>', methods=['GET', 'POST'])
def edit_student(student_id):
    student = Student.query.get_or_404(student_id)
    if request.method == 'POST':
        student.name = request.form['name']
        student.email = request.form['email']
        student.student_id = request.form['student_id']
        student.phone = request.form.get('phone', '')
        
        try:
            db.session.commit()
            flash('Student updated successfully!', 'success')
            return redirect(url_for('students'))
        except Exception as e:
            db.session.rollback()
            flash('Error updating student.', 'error')
    return render_template('edit_student.html', student=student)

@app.route('/students/delete/<int:student_id>', methods=['POST'])
def delete_student(student_id):
    student = Student.query.get_or_404(student_id)
    # Check if student has active transactions
    active_transactions = Transaction.query.filter_by(
        student_id=student_id,
        status='issued'
    ).count()
    
    if active_transactions > 0:
        flash('Cannot delete student. They have active book issues.', 'error')
        return redirect(url_for('students'))
    
    try:
        db.session.delete(student)
        db.session.commit()
        flash('Student deleted successfully!', 'success')
    except Exception as e:
        db.session.rollback()
        flash('Error deleting student.', 'error')
    return redirect(url_for('students'))

# Issue & Return Routes
@app.route('/issue', methods=['GET', 'POST'])
def issue_book():
    if request.method == 'POST':
        book_id = int(request.form['book_id'])
        student_id = int(request.form['student_id'])
        
        book = Book.query.get_or_404(book_id)
        student = Student.query.get_or_404(student_id)
        
        if book.available_copies <= 0:
            flash('Book is not available!', 'error')
            return redirect(url_for('issue_book'))
        
        # Check if student already has this book
        existing = Transaction.query.filter_by(
            book_id=book_id,
            student_id=student_id,
            status='issued'
        ).first()
        
        if existing:
            flash('Student already has this book issued!', 'error')
            return redirect(url_for('issue_book'))
        
        due_date = datetime.utcnow() + timedelta(days=DAYS_ALLOWED)
        
        transaction = Transaction(
            book_id=book_id,
            student_id=student_id,
            due_date=due_date
        )
        
        book.available_copies -= 1
        
        try:
            db.session.add(transaction)
            db.session.commit()
            flash(f'Book "{book.title}" issued to {student.name} successfully!', 'success')
            return redirect(url_for('admin_dashboard'))
        except Exception as e:
            db.session.rollback()
            flash('Error issuing book.', 'error')
    
    books = Book.query.filter(Book.available_copies > 0).all()
    students = Student.query.all()
    return render_template('issue_book.html', books=books, students=students)

@app.route('/return/<int:transaction_id>', methods=['POST'])
def return_book(transaction_id):
    transaction = Transaction.query.get_or_404(transaction_id)
    redirect_to = request.args.get('next', 'admin_dashboard')
    
    if transaction.status == 'returned':
        flash('Book already returned!', 'error')
        if redirect_to == 'history':
            return redirect(url_for('history'))
        return redirect(url_for('admin_dashboard'))
    
    transaction.return_date = datetime.utcnow()
    transaction.status = 'returned'
    transaction.fine_amount = calculate_fine(transaction.due_date, transaction.return_date)
    
    book = transaction.book
    book.available_copies += 1
    
    try:
        db.session.commit()
        if transaction.fine_amount > 0:
            flash(f'Book returned. Fine: ₹{transaction.fine_amount:.2f}', 'warning')
        else:
            flash('Book returned successfully!', 'success')
    except Exception as e:
        db.session.rollback()
        flash('Error returning book.', 'error')
    
    if redirect_to == 'history':
        return redirect(url_for('history'))
    return redirect(url_for('admin_dashboard'))

# History & Logs
@app.route('/history')
def history():
    search = request.args.get('search', '')
    status_filter = request.args.get('status', 'all')
    
    query = Transaction.query
    
    if status_filter != 'all':
        query = query.filter_by(status=status_filter)
    
    if search:
        query = query.join(Book).join(Student).filter(
            db.or_(
                Book.title.contains(search),
                Student.name.contains(search),
                Student.student_id.contains(search)
            )
        )
    
    transactions = query.order_by(Transaction.issue_date.desc()).all()
    now = datetime.utcnow()
    
    return render_template('history.html', transactions=transactions, search=search, status_filter=status_filter, now=now)

# Live Search API
@app.route('/api/search')
def api_search():
    query = request.args.get('q', '')
    results = {
        'books': [],
        'students': []
    }
    
    if query:
        books = Book.query.filter(
            db.or_(
                Book.title.contains(query),
                Book.author.contains(query),
                Book.isbn.contains(query)
            )
        ).limit(5).all()
        
        students = Student.query.filter(
            db.or_(
                Student.name.contains(query),
                Student.email.contains(query),
                Student.student_id.contains(query)
            )
        ).limit(5).all()
        
        results['books'] = [{
            'id': b.id,
            'title': b.title,
            'author': b.author,
            'available': b.available_copies
        } for b in books]
        
        results['students'] = [{
            'id': s.id,
            'name': s.name,
            'student_id': s.student_id,
            'email': s.email
        } for s in students]
    
    return jsonify(results)

if __name__ == '__main__':
    app.run(debug=True)

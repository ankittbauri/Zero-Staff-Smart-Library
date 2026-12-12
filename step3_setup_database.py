import sqlite3
import os

# database ফোল্ডার নিশ্চিত করা
os.makedirs("database", exist_ok=True)

# ডেটাবেস কানেকশন তৈরি
conn = sqlite3.connect("database/library.db")
cursor = conn.cursor()

# ১. বইয়ের টেবিল (books) তৈরি
cursor.execute('''
CREATE TABLE IF NOT EXISTS books (
    book_id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    author TEXT NOT NULL,
    category TEXT NOT NULL,
    shelf_location TEXT NOT NULL,
    available_copies INTEGER NOT NULL
)
''')

# ২. বই নেওয়া ও জমা দেওয়ার হিসাবের টেবিল (transactions) তৈরি
cursor.execute('''
CREATE TABLE IF NOT EXISTS transactions (
    tx_id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id TEXT NOT NULL,
    student_name TEXT NOT NULL,
    book_id INTEGER NOT NULL,
    book_title TEXT NOT NULL,
    action TEXT NOT NULL,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
)
''')

# আগে থেকে ডেটা না থাকলে কিছু নমুনা বই যোগ করা
cursor.execute("SELECT COUNT(*) FROM books")
if cursor.fetchone()[0] == 0:
    sample_books = [
        ("Python Crash Course", "Eric Matthes", "Programming", "Shelf A-1", 3),
        ("Introduction to Algorithms", "Thomas H. Cormen", "Computer Science", "Shelf A-2", 2),
        ("Clean Code", "Robert C. Martin", "Software Engineering", "Shelf B-1", 4),
        ("Artificial Intelligence: A Modern Approach", "Stuart Russell", "AI & ML", "Shelf B-3", 2),
        ("Basic Electrical Engineering", "D.C. Kulshreshtha", "Electrical Engineering", "Shelf C-1", 5),
        ("Control Systems Engineering", "Norman S. Nise", "Electrical Engineering", "Shelf C-2", 3)
    ]
    cursor.executemany('''
    INSERT INTO books (title, author, category, shelf_location, available_copies)
    VALUES (?, ?, ?, ?, ?)
    ''', sample_books)
    print("✅ লাইব্রেরির ডেটাবেসে ৬টি বই সফলভাবে যুক্ত করা হয়েছে!")
else:
    print("ℹ️ ডেটাবেস আগে থেকেই তৈরি করা আছে।")

conn.commit()
conn.close()
print("📁 ডেটাবেস ফাইল তৈরি হয়েছে: database/library.db")

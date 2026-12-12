import os
import sqlite3
import pyttsx3
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

# ভয়েস ইঞ্জিন সেটআপ
engine = pyttsx3.init()
def speak(text):
    print(f"\n🤖 AI Librarian: {text}")
    engine.say(text)
    engine.runAndWait()

# ডেটাবেস ফাংশনসমূহ (যেগুলো AI এজেন্ট নিজে থেকে কল করবে)
def search_books(query: str) -> str:
    """বইয়ের নাম, লেখক বা বিষয় দিয়ে লাইব্রেরির ডেটাবেসে বই খোঁজার ফাংশন।"""
    conn = sqlite3.connect("database/library.db")
    cursor = conn.cursor()
    cursor.execute('''
        SELECT book_id, title, author, shelf_location, available_copies 
        FROM books 
        WHERE title LIKE ? OR author LIKE ? OR category LIKE ?
    ''', (f'%{query}%', f'%{query}%', f'%{query}%'))
    results = cursor.fetchall()
    conn.close()

    if not results:
        return f"'{query}' সম্পর্কিত কোনো বই লাইব্রেরিতে পাওয়া যায়নি।"
    
    response = "লাইব্রেরিতে পাওয়া বইগুলোর তালিকা:\n"
    for b_id, title, author, shelf, copies in results:
        response += f"- ID: {b_id} | {title} (লেখক: {author}) | অবস্থান: {shelf} | খালি কপি: {copies}টি\n"
    return response

def issue_book(book_id: int, student_id: str, student_name: str) -> str:
    """শিক্ষার্থীর নামে বই ইস্যু করার এবং ডেটাবেস থেকে কপি কমানোর ফাংশন।"""
    conn = sqlite3.connect("database/library.db")
    cursor = conn.cursor()
    cursor.execute("SELECT title, available_copies FROM books WHERE book_id = ?", (book_id,))
    book = cursor.fetchone()

    if not book:
        conn.close()
        return f"বই আইডি {book_id} পাওয়া যায়নি।"
    
    title, copies = book
    if copies <= 0:
        conn.close()
        return f"দুঃখিত, '{title}' বইটির কোনো কপি বর্তমানে খালি নেই।"

    # কপি ১টি কমানো এবং ট্রানজ্যাকশন সেভ করা
    cursor.execute("UPDATE books SET available_copies = available_copies - 1 WHERE book_id = ?", (book_id,))
    cursor.execute('''
        INSERT INTO transactions (student_id, student_name, book_id, book_title, action)
        VALUES (?, ?, ?, ?, 'ISSUED')
    ''', (student_id, student_name, book_id, title))
    
    conn.commit()
    conn.close()
    return f"সফলভাবে '{title}' বইটি {student_name} (ID: {student_id})-এর নামে ইস্যু করা হয়েছে।"

def return_book(book_id: int, student_id: str, student_name: str) -> str:
    """শিক্ষার্থীর কাছ থেকে বই ফেরত নেওয়ার এবং ডেটাবেসে কপি বাড়ানোর ফাংশন।"""
    conn = sqlite3.connect("database/library.db")
    cursor = conn.cursor()
    cursor.execute("SELECT title FROM books WHERE book_id = ?", (book_id,))
    book = cursor.fetchone()

    if not book:
        conn.close()
        return f"বই আইডি {book_id} পাওয়া যায়নি।"

    title = book[0]
    cursor.execute("UPDATE books SET available_copies = available_copies + 1 WHERE book_id = ?", (book_id,))
    cursor.execute('''
        INSERT INTO transactions (student_id, student_name, book_id, book_title, action)
        VALUES (?, ?, ?, ?, 'RETURNED')
    ''', (student_id, student_name, book_id, title))

    conn.commit()
    conn.close()
    return f"ধন্যবাদ! '{title}' বইটি {student_name}-এর কাছ থেকে সফলভাবে ফেরত নেওয়া হয়েছে।"

# Gemini AI এজেন্ট সেটআপ
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def start_librarian_chat(student_name="Ankit Bauri", student_id="101"):
    system_instruction = f"""
    তুমি একটি Zero-Staff Smart Library-এর একজন ভদ্র ও বুদ্ধিমান AI Librarian Agent।
    বর্তমানে তোমার সামনে যে শিক্ষার্থী দাঁড়িয়ে আছে তার নাম: {student_name} এবং Student ID: {student_id}।
    তোমার কাজ:
    1. শিক্ষার্থী কোনো বই খুঁজলে `search_books` টুল ব্যবহার করে বইটির নাম, লেখক, সেলফ নম্বর (Shelf Location) এবং কয়টি কপি আছে তা জানানো।
    2. শিক্ষার্থী বই নিতে বা ইস্যু করতে চাইলে `issue_book` টুল ব্যবহার করে তার নামে বইটি ইস্যু করা (আগে বইয়ের ID নিশ্চিত হয়ে নেবে)।
    3. শিক্ষার্থী বই ফেরত দিতে চাইলে `return_book` টুল ব্যবহার করে বইটি জমা নেওয়া।
    4. উত্তরগুলো সংক্ষিপ্ত, স্পষ্ট এবং সহজ ভাষায় (ইংরেজি বা বাংলায়—শিক্ষার্থী যে ভাষায় কথা বলবে) দেবে, কারণ তোমার উত্তরগুলো ভয়েসের মাধ্যমে পড়ে শোনানো হবে (তাই উত্তরে কোনো স্টার চিহ্ন * বা ইমোজি ব্যবহার করবে না)।
    """

    chat = client.chats.create(
        model="gemini-3.5-flash-lite",
        config=types.GenerateContentConfig(
            system_instruction=system_instruction,
            tools=[search_books, issue_book, return_book],
            temperature=0.3
        )
    )

    speak(f"Welcome to the Smart Library, {student_name}. How can I help you today?")

    while True:
        user_input = input("\n👤 আপনি (লেখা বন্ধ করতে 'exit' লিখুন): ").strip()
        if user_input.lower() in ["exit", "quit", "bye"]:
            speak("Thank you for visiting the Smart Library. Goodbye!")
            break
        if not user_input:
            continue

        try:
            response = chat.send_message(user_input)
            speak(response.text)
        except Exception as e:
            print(f"⚠️ একটি সমস্যা হয়েছে: {e}")

if __name__ == "__main__":
    start_librarian_chat()

import requests
import sqlite3

def get_books():
    url = "https://openlibrary.org/search.json?q=python&limit=10"
    response = requests.get(url)
    data = response.json()
    return data["docs"]

def save_books(books):
    conn = sqlite3.connect("books.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            author TEXT,
            year INTEGER
        )
    """)

    for book in books:
        title = book.get("title")
        author = ", ".join(book.get("author_name", ["Unknown"]))
        year = book.get("first_publish_year")
        cursor.execute("INSERT INTO books (title, author, year) VALUES (?, ?, ?)",
                       (title, author, year))

    conn.commit()
    conn.close()

def show_books():
    conn = sqlite3.connect("books.db")
    cursor = conn.cursor()
    cursor.execute("SELECT title, author, year FROM books")
    for row in cursor.fetchall():
        print("Title:", row[0], "| Author:", row[1], "| Year:", row[2])
    conn.close()

books = get_books()
save_books(books)
show_books()

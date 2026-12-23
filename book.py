import requests
import sqlite3
import sys

url="https://openlibrary.org/search.json?q=programming&limit=5"
try:
   response=requests.get(url,timeout=10)
   response.raise_for_status()
   data=response.json()
   books=data.get("docs",[])
except requests.exceptions.HTTPError as e:
    print("HTTP ERROR",e)
    sys.exit(1)
except requests.exceptions.Timeout:
    print("The API request Timed out")
    sys.exit(1)
except requests.exceptions.ConnectionError:
    print("unable to connect to API")
    sys.exit(1)
except requests.exceptions.JSONDecodeError:
    print("The API returned Invalid JSON")
    sys.exit(1)
with sqlite3.connect("books.db") as connection:
    connection.execute("""
        CREATE TABLE IF NOT EXISTS books(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            author TEXT,
            publication_year INTEGER,
            UNIQUE(title,author)
)
""")        
    for book in books:
        title=book.get("title","unknown")
        author_name=book.get("author_name",[])
        author=author_name[0] if author_name else "unknown"
        year=book.get("first_publish_year")
        connection.execute(
            "INSERT OR IGNORE INTO books(title,author,publication_year) VALUES(?,?,?)",
            (title,author,year)
    )
        print("Title:",title)
        print("Author:",author_name)
        print("Year:",year)
        print("----------------------------")
    connection.commit()
    cursor=connection.execute("SELECT * FROM books")
    rows=cursor.fetchall()
    for row in rows:
        print(row)






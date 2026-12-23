import csv
import sqlite3
import sys
inserted=0
skipped=0
try:
    with sqlite3.connect("users.db") as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS users(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL
                
    )
    """)  

        with open("users.csv",mode="r",encoding="utf-8")as f:
            reader=csv.DictReader(f)
            for row in reader:
                name=row["name"].strip()
                email=row["email"].strip()
                if not name or "@" not in email:
                    print("Invalid record skipped:",name,email)
                    skipped+=1
                    continue
                cursor=connection.execute(
                    "INSERT OR IGNORE INTO users(name,email) VALUES(?,?)",
                    (name,email)
                    )
                if cursor.rowcount==1:
                    inserted+=1
                else:
                    skipped+=1
                print("Name:",name)
                print("Email:",email)
                print("----------------")
        connection.commit()
        print("Stored record in sqlite Database")
        for db_row in connection.execute("SELECT * FROM users"):
            print(db_row)
except FileNotFoundError:
    print("Error:users.csv not found")
    sys.exit(1)

print("Total inserted",inserted)
print("Total skipped:",skipped)


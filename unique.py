#unique is a rule on column that tells the database to refuse any row value that already exists in that column

import sqlite3
connection = sqlite3.connect('Techwithkanchan.db')
cursor = connection.cursor()
cursor.execute("""CREATE TABLE IF NOT EXISTS sample2(
    id INTEGER PRIMARY KEY,
    name VARCHAR(20) NOT NULL,
    contacts INTEGER UNIQUE)""")

try:
    cursor.execute("INSERT INTO sample2 (name, Contacts) VALUES (?, ?)", ('Kanchan', '981100000'))
    cursor.execute("INSERT INTO sample2 (name, Contacts) VALUES (?, ?)", ("Harry", "981000000"))
    connection.commit()
except sqlite3.IntegrityError as e:
    print("Blocked:", e)  #unique constaint failed sample2.contact

connection.close()
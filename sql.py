#day 1 just a setup and testing
import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password=input("Password: "),
)
cur = conn.cursor()

cur.execute("CREATE DATABASE IF NOT EXISTS mydb")
cur.execute("USE mydb")

cur.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(50) NOT NULL,
        house VARCHAR(20) NOT NULL
    )
""")

cur.execute("INSERT INTO students (name, house) VALUES (%s, %s)", ("Harry", "Gryffindor"))
conn.commit()

cur.execute("SELECT name, house FROM students ORDER BY name")
for row in cur.fetchall():
    print(row)

cur.close()
conn.close()
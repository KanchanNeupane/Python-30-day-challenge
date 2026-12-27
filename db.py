#tables,rows(has information associated with a person), columns(has headers ex name age fav_food...) inserting and selecting, linking tables
import mysql.connector
from datetime import datetime

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password=input("Password: "),
    database ="kanchan"
)

'''cursor object'''
mycursor = db.cursor() 
'''smallint since age doesnt take that much of a large space in bit or byte and unsigned since we take +ve integeres, auto increment adds increment auto'''
# mycursor.execute("CREATE TABLE Person (name VARCHAR(50), age smallint UNSIGNED, personID int PRIMARY KEY AUTO_INCREMENT)")

'''Here enum describes gender male female or others, datetime takes current datetime'''
# mycursor.execute("CREATE TABLE Citizens (name varchar(50) NOT NULL, created datetime NOT NULL, gender ENUM('M','F','O') NOT NULL, id int PRIMARY KEY NOT NULL AUTO_INCREMENT)")

'''To show table citizens with its type and col names and all'''
# mycursor.execute("DESCRIBE Citizens")

'''To add values inside the column'''
# mycursor.execute("INSERT INTO Person (name, age) VAlUES (%s,%s)",("Anamika", 19))
# mycursor.execute("INSERT INTO Citizens (name, created, gender) VALUES(%s,%s,%s)", ("Parvati", datetime.now(), "F"))
# db.commit()

'''To show whole Person Table with its values'''
# mycursor.execute("SELECT * FROM Person")

'''To show specific values from a specific table, here having gender male and ordered by descending'''
# mycursor.execute("SELECT * FROM Citizens WHERE gender = 'M' ORDER BY id DESC")


'''To add new column, use of alter'''
mycursor.execute("ALTER TABLE Citizens ADD COLUMN Last_name VARCHAR(50) NOT NULL")

'''To delete or drop a column'''
# mycursor.execute("ALTER TABLE Citizens DROP Fav_food")
# mycursor.execute("ALTER TABLE Citizens CHANGE name first_name VARCHAR(50)")

'''To show table with its types'''
mycursor.execute("DESCRIBE Citizens")

'''To show only one first column without using loop'''
# print(mycursor.fetchone())

'''To show database with loop'''
for x in mycursor:
    print(x)

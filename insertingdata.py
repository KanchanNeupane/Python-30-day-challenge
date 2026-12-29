import sqlite3
connection = sqlite3.connect('Techwithkanchan.db')
cursor = connection.cursor()

students = [('Kanchan', 'Neupane', '981100000', '2006-07-07'),
            ('Random', 'Nepali', '971000000', '2006-06-07'),
            ('Harry', 'Potter', '981000000', '2002-01-03'),
            ('Bleh', 'Barber', '975100000', '2001-09-11')]

for i in range (len(students)):
    First_name = students[i][0]
    Last_name = students[i][1]
    Contacts = students[i][2]
    DOB = students[i][3]
    cursor.execute("INSERT INTO sample VALUES (?,?,?,?)", (First_name, Last_name, DOB, Contacts))
    

#must commit data or no change will be saved
connection.commit()
connection.close()
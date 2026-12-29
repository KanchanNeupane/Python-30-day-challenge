import sqlite3
connection = sqlite3.connect('Techwithkanchan.db')
cursor = connection.cursor()

cursor.execute("""SELECT sample.First_name, sample.Last_name, sample2.name, sample2.Contacts
    FROM sample
    JOIN sample2 ON sample.Contacts = sample2.Contacts
""")

results = cursor.fetchall()
for row in results:
    print(row)
    
connection.close()
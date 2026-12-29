import sqlite3
connection = sqlite3.connect('Techwithkanchan.db')
cursor = connection.cursor()

cursor.execute('''DELETE FROM sample WHERE First_name = "python Bleh";''')



connection.commit()
connection.close()
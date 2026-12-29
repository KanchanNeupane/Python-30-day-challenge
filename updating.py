#updating the db
import sqlite3
connection = sqlite3.connect('Techwithkanchan.db')
cursor = connection.cursor()

cursor.execute('''UPDATE sample SET First_name="python Bleh" WHERE First_name ="Bleh";''')
connection.commit()

connection.close()
# create table and db in python for sql

import sqlite3
connection = sqlite3.connect('Techwithkanchan.db')
cursor = connection.cursor()

#name, dob, email and contacts
sql_command = """CREATE TABLE sample(
First_name VARCHAR(50), 
Last_Name VARCHAR(50), 
DOB DATE, 
Contacts INTEGER)"""
cursor.execute(sql_command)

connection.close()
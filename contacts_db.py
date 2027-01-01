import sqlite3
 
db = "contacts.db"
def get_connection() -> sqlite3.Connection:
    connection = sqlite3.connect('contacts.db')
    connection.execute("""CREATE TABLE IF NOT EXISTS contacts(id INTEGER PRIMARY KEY, name TEXT NOT NULL, email TEXT NOT NULL UNIQUE, phone TEXT NOT NULL)""")
    return connection

def add_contact_db(name: str, email: str, phone: str)-> None:
    connection = get_connection()
    try:
        with connection:
           connection.execute(
            "INSERT INTO contacts (name, email, phone) VALUES (?, ?, ?)",
                (name, email, phone),
             )
    except sqlite3.IntegrityError:
            raise ValueError("That email already exists")
    finally:
        connection.close() 
        
        
def list_contacts_db() -> list[tuple]:
    connection = get_connection()

    try:
        rows = connection.execute(
            "SELECT name, email, phone FROM contacts ORDER BY name"
        ).fetchall()

        return rows

    finally:
        connection.close()
        
def update_contact_db(email: str, new_name: str) -> None:
    connection = get_connection()
    try:
      with connection:
        cursor = connection.execute(
            "UPDATE contacts SET name = ? WHERE email = ?", (new_name, email)
        )
        return cursor.rowcount > 0
    finally:
      connection.close()
    
    
    
def delete_contact_db(email: str) -> bool:
    connection = get_connection()
    try:
      with connection:
        cursor = connection.execute("DELETE FROM contacts WHERE email = ?", (email,))
      return cursor.rowcount > 0
    finally:
        connection.close()


    
def search_contacts_db(term: str) -> list[tuple]:
    connection = get_connection()
    rows = connection.execute("SELECT name, email, phone FROM contacts WHERE name LIKE ? ORDER BY name",
        (f"%{term}%",),
    ).fetchall()
    connection.close()
    return rows

    
if __name__ == "__main__":
    contacts = [('Kanchan', 'kanchan@gmail.com', '9811000000' ),
        ('Random', 'random@gmail.com', '9710000000'),
        ('Harry', 'harry@hotmail.com', '9810000000'),
          ('Bleh', 'bleh20@gmail.com', '9751000000')]

    for name, email, phone in contacts:
       try:
          add_contact_db(name, email, phone)
       except ValueError as e:
         print(f"{email}: {e}")

update_contact_db("bleh20@gmail.com", "Python Bleh")  
list_contacts_db()

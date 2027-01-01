import argparse

from contacts import Contact
from contacts_db import(
    add_contact_db,
    list_contacts_db,
    delete_contact_db,
    search_contacts_db,
    update_contact_db,
)

def add() -> None:
    while True:
        try:
            contact = Contact(input("Name: "), input("Email: "), input("Phone: "))
            add_contact_db(contact.name, contact.email, contact.phone)
        except ValueError as e:
            print(e)
        else:
            print(f"Saved: {contact}")
            break
        
def show(rows: list[tuple]) -> None:
    if not rows:
      print("No contacts found")
      return 
  
    for name, email, phone in rows:
      print(f"{name} | {email} | {phone}")
    

def main() -> None:
    parser = argparse.ArgumentParser(description="Contact book (SQLite)")
    parser.add_argument("command", choices=["add", "list", "search", "delete", "edit"])
    parser.add_argument("value", nargs="?", default="")
    parser.add_argument("--name", help="new name, used with edit")
    args = parser.parse_args()

    if args.command == "add":
        add()
        
    elif args.command == "list":
        show(list_contacts_db()) 
        # here empty term that matches everyone
    elif args.command == "search":
        show(search_contacts_db(args.value))
        
    elif args.command == "delete":
       if not args.value:
           parser.error("usage: python app.py delete EMAIL")
           
           deleted = delete_contact_db(args.value)
           
           print("Deleted" if deleted else "No contact with that email")
           
           
    elif args.command == "edit":
        if not args.value or not args.name:
            parser.error("usage: python app.py edit EMAIL --name NEW_NAME")
        updated = update_contact_db(args.value, args.name)
        
        print("Contact Updated" if updated else "No contact with that email")


if __name__ == "__main__":
    main()
import csv
import re
import argparse

csv_file = "contacts.csv"
fields = ["name", "email", "phone"]


class Contact:
    def __init__(self, name: str, email: str, phone: str)-> None:
        self.name = name
        self.email = email
        self.phone = phone

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, name: str) -> None:
        if not name.strip():
            raise ValueError("Missing name")
        self._name = name.strip().title()

    @property
    def email(self) -> str:
        return self._email

    @email.setter
    def email(self, email: str) -> None:
        if not re.fullmatch(r"[a-z0-9]+(?:[._-][a-z0-9]+)*@[a-z0-9-]+(?:\.[a-z0-9-]+)*\.[a-z]{2,}", email.strip(), re.IGNORECASE):
            raise ValueError("Invalid email")
        self._email = email.strip().lower()

    @property
    def phone(self) -> str:
        return self._phone

    @phone.setter
    def phone(self, phone: str) -> None:
        digits = re.sub(r"[\s-]", "", phone)
        if not re.fullmatch(r"\d{10}", digits):
            raise ValueError("Phone must be 10 digits")
        self._phone = digits

    def __str__(self) -> str:
        return f"{self.name} | {self.email} | {self.phone}"

    @classmethod
    def from_row(cls, row: dict[str, str]) -> "Contact":
        return cls(row["name"], row["email"], row["phone"])

    def to_row(self) -> dict[str, str]:
        return {"name": self.name, "email": self.email, "phone": self.phone}


def load_contacts() -> list[Contact]:
    try:
        with open(csv_file, newline="") as file:
            return [Contact.from_row(row) for row in csv.DictReader(file)]
    except FileNotFoundError:
        return []


def save_contacts(contacts: list[Contact]) -> None:
    with open(csv_file, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        for contact in contacts:
            writer.writerow(contact.to_row())


def add_contact() -> None:
    contacts = load_contacts()
    emails = {c.email for c in contacts}

    while True:
        name = input("Name: ")
        email = input("Email: ")
        phone = input("Phone: ")
        try:
            contact = Contact(name, email, phone)  #setters validation 
        except ValueError as e:
            print(e)
            continue
        if contact.email in emails:
            print("That email already exists")
            continue
        break

    contacts.append(contact)
    save_contacts(contacts)
    print(f"Saved: {contact}")


def list_contacts() -> None:
    contacts = load_contacts()
    if not contacts:
        print("No contacts yet")
        return
    for contact in sorted(contacts, key=lambda c: c.name):
        print(contact)
        

def search_contacts(term: str) -> None:
    contacts = load_contacts()
    matches = [c for c in contacts if term.lower() in c.name.lower()]
    if not matches:
        print("No matches Found")
        return
    for contact in sorted(matches, key=lambda c: c.name):
        print(contact)
        
        
def delete_contact(email:str) -> None:
    contacts = load_contacts()
    remaining =[c for c in contacts if c.email != email.strip().lower()]
    if len(remaining)== len(contacts):
        print("No contact with that email")
        return
    save_contacts(remaining)
    print(f"Deleted {email}")

def main() -> None:
    parser = argparse.ArgumentParser(description="Contact book")
    parser.add_argument(
        "command",
        choices=["add", "list", "search", "delete"],
        help="add, list, search(by name) or delete (by email)",
        )
    parser.add_argument("value", nargs="?", default="", help="name to search or email to delete")
    args = parser.parse_args()

    if args.command == "add":
        add_contact()
    elif args.command == "list":
        list_contacts()
    elif args.command == "search":
        search_contacts(args.value)
    elif args.command == "delete":
        if not args.value:
            parser.error("Delete needs an email, eg python contacts.py delete bartika@gmail.com")
        delete_contact(args.value)


if __name__ == "__main__":
    main()
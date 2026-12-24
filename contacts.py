import csv
import re

#csv link
csv_file = "contacts.csv"

fields = ["name", "email", "phone"]


class Contact:
    def __init__(self, name:str, email:str, phone:str):
        self.name = name
        self.email = email
        self.phone = phone
        
    @property #getter for name
    def name(self) -> str:
        return self._name
    
    @name.setter
    def name(self, name:str) -> None:
        if not name.strip():
            raise ValueError("Missing name")
        self._name = name.strip().title()
        
    @property #emailgetter
    def email(self) -> str:
        return self._email
    
    @email.setter
    def email(self, email:str) -> None:
        if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[a-z]{2,}", email.strip(), re.IGNORECASE):
             raise ValueError("Invalid email")
        self._email = email.strip().lower()
             
    @property #phone getter
    def phone(self) -> str:
        return self._phone
    
    @phone.setter
    def phone(self, phone: str)-> None:
        digits = re.sub(r"[\s-]","",phone)
        if not re.fullmatch(r"\d{10}", digits):
            raise ValueError("Phone must be 10 digits")
        self._phone = digits
        
        
    def __str__(self) -> str:
        return f"{self.name} | {self.email} |{self.phone}"
    
    
    @classmethod
    def from_row(cls, row: dict[str, str]) -> "Contact":
        return cls(row["name"], row["email"], row["phone"])
    
    def to_row(self) -> dict[str,str]:
        return {"name": self.name, "email":self.email, "phone": self.phone}
    

#to load contacts
def load_contacts() -> list[Contact]:
    try:
        with open(csv_file, newline="") as file:
            return [Contact.from_row(row) for row in csv.DictReader(file)]
    except FileNotFoundError:
        return []
    
    
#to write the contacts in csv file
def save_contacts(contacts: list[Contact]) -> None:
    with open (csv_file, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames = fields)
        writer.writeheader()
        for contact in contacts:
            writer.writerow(contact.to_row())
   

         
def main() -> None:
    contacts = load_contacts()

    while True:
        name = input("Name: ")
        email = input("Email: ")
        phone = input("Phone: ")
        try:
            contact = Contact(name, email, phone)  # setters validate here
        except ValueError as e:
            print(e)
        else:
            break

    contacts.append(contact)
    save_contacts(contacts)
    print(f"Saved: {contact}")


if __name__ == "__main__":
    main()
from contact import Contact


class ContactManager:
    def __init__(self):
        self.contacts = {}

    def add_contact(self, name, phone, email, address):
        contact = Contact(name, phone, email, address)

        if contact.phone in self.contacts:
            raise ValueError("Phone number already exists")

        self.contacts[contact.phone] = contact

    def find_contact(self, phone):
        return self.contacts.get(phone.strip())
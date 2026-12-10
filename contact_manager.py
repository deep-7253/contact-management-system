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

    def update_contact(self, old_phone, name, phone, email, address):
        old_phone = old_phone.strip()

        if old_phone not in self.contacts:
            raise ValueError("Contact not found")

        contact = Contact(name, phone, email, address)

        if contact.phone != old_phone and contact.phone in self.contacts:
            raise ValueError("Phone number already exists")

        del self.contacts[old_phone]
        self.contacts[contact.phone] = contact

    def delete_contact(self, phone):
        phone = phone.strip()

        if phone not in self.contacts:
            raise ValueError("Contact not found")

        del self.contacts[phone]

    def get_all_contacts(self):
        return list(self.contacts.values())
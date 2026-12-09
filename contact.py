class Contact:
    def __init__(self, name, phone, email, address):
        if not name.strip():
            raise ValueError("Name cannot be empty")

        if not phone.strip():
            raise ValueError("Phone number cannot be empty")

        self.name = name.strip()
        self.phone = phone.strip()
        self.email = email.strip()
        self.address = address.strip()
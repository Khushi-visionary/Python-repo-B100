class Supplier:
    def __init__(self, supplier_id, name, email, phone):
        self.supplier_id = supplier_id.strip().upper()
        self.name = name.strip()
        self.email = email.strip()
        self.phone = phone.strip()

        if not self.supplier_id or not self.name:
            raise ValueError("Enter a supplier ID and company name.")
        if not self.has_valid_email():
            raise ValueError("Enter an email such as info@example.com.")

    def has_valid_email(self):
        if self.email.count("@") != 1 or " " in self.email:
            return False
        username, domain = self.email.split("@")
        if not username or "." not in domain:
            return False
        return not domain.startswith(".") and not domain.endswith(".")

    def __str__(self):
        return f"{self.supplier_id} - {self.name} | {self.email} | {self.phone}"

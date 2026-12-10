class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email

    def __str__(self):
        return f"User {self.name}"


class Product:
    def __init__(self, name, price, description):
        if price < 0:
            raise ValueError("Price cannot be negative")

        self.name = name
        self.price = price
        self.description = description

from math import isfinite

from exceptions import InsufficientStockError


class Product:
    def __init__(self, sku, name, price, quantity, supplier_id, reorder_level=5):
        self.sku = sku.strip().upper()
        self.name = name.strip()
        self.price = float(price)
        self.quantity = int(quantity)
        self.supplier_id = supplier_id.strip().upper()
        self.reorder_level = int(reorder_level)

        if not self.sku or not self.name:
            raise ValueError("Enter a product code and name.")
        if not isfinite(self.price) or self.price < 0:
            raise ValueError("Enter a valid price of zero or more.")
        if self.quantity < 0 or self.reorder_level < 0:
            raise ValueError("Stock and reorder level cannot be negative.")

    def is_low_stock(self):
        return self.quantity <= self.reorder_level

    def add_stock(self, units):
        if units <= 0:
            raise ValueError("Add at least one unit.")
        self.quantity += units

    def remove_stock(self, units):
        if units <= 0:
            raise ValueError("Sell at least one unit.")
        if units > self.quantity:
            raise InsufficientStockError(f"Only {self.quantity} units of {self.name} left.")
        self.quantity -= units

    def __str__(self):
        details = f"{self.sku} - {self.name} | EUR {self.price:.2f} | Stock: {self.quantity}"
        if self.is_low_stock():
            details += " [LOW STOCK]"
        return details

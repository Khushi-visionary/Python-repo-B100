import csv
from datetime import date
from pathlib import Path

from product import Product
from sale import Sale
from supplier import Supplier


class DataStore:
    def __init__(self, folder="data"):
        self.folder = Path(folder)
        self.folder.mkdir(exist_ok=True, parents=True)

    def read_rows(self, filename):
        path = self.folder / filename
        if not path.exists():
            return []
        with open(path, encoding="utf-8", newline="") as file:
            return list(csv.DictReader(file))

    def load_all(self):
        suppliers = {}
        for row in self.read_rows("suppliers.csv"):
            supplier = Supplier(row["supplier_id"], row["name"], row["email"], row["phone"])
            suppliers[supplier.supplier_id] = supplier

        products = {}
        for row in self.read_rows("products.csv"):
            product = Product(row["sku"], row["name"], row["price"], row["quantity"],
                              row["supplier_id"], row["reorder_level"])
            products[product.sku] = product

        sales = []
        for row in self.read_rows("sales.csv"):
            day = date.fromisoformat(row["sale_date"])
            sale = Sale(row["sale_id"], row["sku"], row["quantity"], row["unit_price"], day)
            sales.append(sale)

        return products, suppliers, sales

    def save_all(self, products, suppliers, sales):
        with open(self.folder / "suppliers.csv", "w", encoding="utf-8", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["supplier_id", "name", "email", "phone"])
            for supplier in suppliers.values():
                writer.writerow([supplier.supplier_id, supplier.name, supplier.email, supplier.phone])

        with open(self.folder / "products.csv", "w", encoding="utf-8", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["sku", "name", "price", "quantity", "supplier_id", "reorder_level"])
            for product in products.values():
                writer.writerow([product.sku, product.name, product.price, product.quantity,
                                 product.supplier_id, product.reorder_level])

        with open(self.folder / "sales.csv", "w", encoding="utf-8", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["sale_id", "sku", "quantity", "unit_price", "sale_date"])
            for sale in sales:
                writer.writerow([sale.sale_id, sale.sku, sale.quantity, sale.unit_price, sale.sale_date])

    def export_report(self, text):
        path = self.folder / "sales_report.txt"
        with open(path, "w", encoding="utf-8") as file:
            file.write(text)
        return path

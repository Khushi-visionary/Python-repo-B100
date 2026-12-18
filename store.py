from exceptions import (
    DuplicateRecordError, ProductNotFoundError,
    SupplierNotFoundError)
from product import Product
from sale import Sale
from storage import DataStore
from supplier import Supplier


class Store:

    def __init__(self, data_store=None):
        if data_store is None:
            data_store = DataStore()
        self.data_store = data_store
        self.products, self.suppliers, self.sales = self.data_store.load_all()

    def save(self):
        self.data_store.save_all(self.products, self.suppliers, self.sales)

    def add_supplier(self, supplier_id, name, email, phone):
        supplier = Supplier(supplier_id, name, email, phone)
        if supplier.supplier_id in self.suppliers:
            raise DuplicateRecordError(
                f"Supplier {supplier.supplier_id} already exists.")
        self.suppliers[supplier.supplier_id] = supplier
        return supplier

    def add_product(self, sku, name, price, quantity, supplier_id,
                    reorder_level=5):
        self.find_supplier(supplier_id)
        product = Product(sku, name, price, quantity, supplier_id,
                          reorder_level)
        if product.sku in self.products:
            raise DuplicateRecordError(
                f"SKU {product.sku} already exists.")
        self.products[product.sku] = product
        return product

    def find_product(self, sku):
        key = str(sku).strip().upper()
        if key not in self.products:
            raise ProductNotFoundError(f"No product with SKU {key}.")
        return self.products[key]

    def find_supplier(self, supplier_id):
        key = str(supplier_id).strip().upper()
        if key not in self.suppliers:
            raise SupplierNotFoundError(f"No supplier with ID {key}.")
        return self.suppliers[key]


    def search_products(self, keyword):
        keyword = keyword.strip().lower()
        results = []
        for product in self.products.values():
            if keyword in product.name.lower() or keyword in product.sku.lower():
                results.append(product)
        return results

    def restock(self, sku, units):
        product = self.find_product(sku)
        product.add_stock(units)
        return product

    def sell(self, sku, units, today=None):
        product = self.find_product(sku)
        highest_id = 0
        for sale in self.sales:
            highest_id = max(highest_id, int(sale.sale_id))

        product.remove_stock(units)
        new_sale = Sale(highest_id + 1, product.sku, units, product.price, today)
        self.sales.append(new_sale)
        return new_sale

    def low_stock_items(self):
        items = []
        for product in self.products.values():
            if product.is_low_stock():
                items.append(product)
        return items

    def inventory_value(self):
        total = 0
        for product in self.products.values():
            total += round(product.price * product.quantity, 2)
        return round(total, 2)

    def sales_report(self, day=None):
        title = "SALES REPORT - all dates"
        if day is not None:
            title = f"SALES REPORT - {day}"

        lines = [title, "=" * 50]
        count = 0
        revenue = 0
        vat = 0
        for sale in self.sales:
            if day is None or sale.sale_date == day:
                lines.append(str(sale))
                count += 1
                revenue += sale.total()
                vat += sale.vat_amount()

        if count == 0:
            lines.append("No sales recorded.")
        lines.append("-" * 50)
        lines.append(f"Transactions: {count}")
        lines.append(f"Revenue (gross): EUR {revenue:.2f}")
        lines.append(f"Included VAT: EUR {vat:.2f}")
        return "\n".join(lines) + "\n"

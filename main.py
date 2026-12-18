from datetime import date

from exceptions import RetailError
from store import Store

MENU = """
--- Retail Store ---
1. List products
2. Search products
3. Add a product
4. Restock a product
5. Sell a product
6. Check low stock
7. List suppliers
8. Add a supplier
9. Sales report
10. Inventory value
0. Save and exit
"""


def read_quantity(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Enter a whole number.")


def add_product(store):
    sku = input("SKU (product code): ")
    name = input("Name: ")
    while True:
        try:
            price = float(input("Price (EUR): "))
            break
        except ValueError:
            print("Enter a price such as 4.99.")
    quantity = read_quantity("Initial quantity: ")
    supplier_id = input("Supplier ID: ")
    store.add_product(sku, name, price, quantity, supplier_id)
    print("Product added.")


def add_supplier(store):
    supplier_id = input("Supplier ID: ")
    name = input("Company name: ")
    email = input("Email: ")
    phone = input("Phone: ")
    store.add_supplier(supplier_id, name, email, phone)
    print("Supplier added.")


def show_report(store):
    choice = input("Today only? (y/n): ").strip().lower()
    if choice == "y":
        report = store.sales_report(date.today())
    elif choice == "n":
        report = store.sales_report()
    else:
        print("Please choose y or n.")
        return
    print(report)
    path = store.data_store.export_report(report)
    print("Report saved to", path)


def main():
    store = Store()
    if not store.suppliers:
        print("Start with option 8 to add your first supplier.")

    while True:
        print(MENU)
        choice = input("Choose an option: ").strip()
        try:
            if choice == "1":
                if not store.products:
                    print("No products yet.")
                for product in store.products.values():
                    print(product)

            elif choice == "2":
                keyword = input("Product name or SKU: ")
                results = store.search_products(keyword)
                if not results:
                    print("No matching products.")
                for product in results:
                    print(product)

            elif choice == "3":
                add_product(store)

            elif choice == "4":
                sku = input("SKU: ")
                units = read_quantity("Units received: ")
                product = store.restock(sku, units)
                print("New stock:", product.quantity)

            elif choice == "5":
                sku = input("SKU: ")
                units = read_quantity("Quantity: ")
                sale = store.sell(sku, units)
                print(sale)

            elif choice == "6":
                items = store.low_stock_items()
                if not items:
                    print("No low-stock products.")
                for product in items:
                    print(product)
                    print("Reorder from:", store.find_supplier(product.supplier_id))

            elif choice == "7":
                if not store.suppliers:
                    print("No suppliers yet.")
                for supplier in store.suppliers.values():
                    print(supplier)

            elif choice == "8":
                add_supplier(store)

            elif choice == "9":
                show_report(store)

            elif choice == "10":
                print(f"Total inventory value: EUR {store.inventory_value():.2f}")

            elif choice == "0":
                store.save()
                print("Data saved. Goodbye!")
                break

            else:
                print("Invalid option, try again.")

        except (RetailError, ValueError, OSError) as error:
            print("Error:", error)


if __name__ == "__main__":
    main()

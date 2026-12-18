# Retail Store Management System

A menu-driven Python application for a small retail store. It manages
**products (stock), suppliers and sales**, warns when stock is low (and shows
the supplier to contact), and produces sales reports. 
I've built this for my project for the module of "Introduction to programming with Python" module at Gisma University of Applied Sciences.

## Key features
- Add, list and search products; restock deliveries
- Sell products with automatic stock update and VAT calculation (single 19% German standard rate, a simplification)
- Low-stock alerts with supplier contact details
- Supplier management with e-mail validation
- Sales report (today or all dates), exported to `data/sales_report.txt`
- Inventory value calculation
- All data stored in CSV files; robust input validation and error handling

## Installation and execution
Requires Python 3.8 or newer.

```bash
git clone <YOUR-REPOSITORY-URL>
cd retail-store-system
python main.py          # start the application
python -m unittest discover -s tests -v   # run the unit tests
```

## Example usage
```
Choose an option: 5
SKU: P001
Quantity: 3
Recorded -> Sale 4: 3 x P001 = EUR 10.47 on 2026-12-16

Choose an option: 5
SKU: P004
Quantity: 50
Error: Only 4 of 'Wireless Mouse' in stock.
```

## Project structure
 File - Purpose
`main.py` - Menu-driven user interface 
`retail_system/product.py` - has `Product` class (stock levels, pricing) 
`retail_system/supplier.py` - the second class which is `Supplier` class (contact details, validation) 
`retail_system/sale.py` -  the third class which is `Sale` class (totals, VAT) 
`store.py`-  the fourth one,`Store` class (business logic) 
`retail_system/storage.py` -  the last and final class,`DataStore` class (CSV file I/O, report export) 
`retail_system/exceptions.py` -  Custom exceptions 
`data/*.csv` - consists of the Sample data (products, suppliers, sales) 
`tests/test_store.py` -  has Unit tests 

## Author

**Name:** Khushi Kaushal
**Module:** B100-Introduction To Computer Programming with Python 
**University:** GISMA University of Applied Sciences




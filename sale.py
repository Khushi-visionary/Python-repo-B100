from datetime import date

VAT_RATE = 0.19


class Sale:
    def __init__(self, sale_id, sku, quantity, unit_price, sale_date=None):
        self.sale_id = str(sale_id)
        self.sku = sku
        self.quantity = int(quantity)
        self.unit_price = float(unit_price)
        if sale_date is None:
            sale_date = date.today()
        self.sale_date = sale_date

    def total(self):
        return round(self.quantity * self.unit_price, 2)

    def vat_amount(self):
        # The price already includes VAT. For example, EUR 119 is EUR 100 plus EUR 19.
        gross = self.total()
        net = gross / (1 + VAT_RATE)
        return round(gross - net, 2)

    def __str__(self):
        return (f"Sale {self.sale_id}: {self.quantity} x {self.sku} = "
                f"EUR {self.total():.2f} on {self.sale_date}")

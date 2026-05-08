
from datetime import datetime


class Sale:
    def __init__(self,client,list_of_products):
        self.client = client
        self.list_of_products = list_of_products
        self.date = datetime.now()
        self.total = self.calculate_total()
        
    def calculate_total(self):
        return sum(product.price for product in self.list_of_products)
    
    def register_sale(self):
        self.client.register_purchase(self)
        return f"Venta registrada: {self.show_information()}"
    
    def show_information(self):
        products = ", ".join(product.name for product in self.list_of_products)
        return f"Cliente: {self.client.name}, Productos: {products}, Total: ${self.total}"
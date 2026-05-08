class Product:
    def __init__(self,name,category,price,amount):
        self.name = name
        self.category=category
        self.price=price
        self.amount=amount
        
    def update_amount(self,amount):
        self.amount = amount
    
    def show_information(self):
        return f"Producto: {self.name}, Categoria: {self.category}, Precio: ${self.price}, Cantidad: {self.amount}"
    
    
     
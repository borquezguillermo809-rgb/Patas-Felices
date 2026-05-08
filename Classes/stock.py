class Stock:
    def __init__(self):
        self.list_of_products = []
        
    def add_product(self,product):
        self.list_of_products.append(product)
      
    def update_stock(self,product,amount):
        for prod in self.list_of_products:
            if prod.name == product.name:
                prod.update_amount(amount)
                
    def alert(self,minimun):
        alert = [prod.name for prod in self.list_of_products if int(prod.amount) < minimun]
        return f"Productos por debajo del minimo: {" , ".join(alert)}" if alert else " No hay ningun producto por debajo del minimo"
    
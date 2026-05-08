class Pets:
    def __init__(self,name,age,health,price):
        self.name = name
        self.age = age
        self.health = health
        self.price = price
        
    def update_information(self,age=None,health=None,price=None):
        if age:
            self.age = age
        if health:
            self.health = health
        if price:
            self.price = price
        
    def show_information(self):
        return f"Mascota: {self.name}, Edad: {self.age}, Salud: {self.health}, Precio: {self.price}"
    
    
    
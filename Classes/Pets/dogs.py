from Classes.Pets.pets import Pets

class Doggs(Pets):
    def __init__(self, name, age, health, price,race,energy,):
        super().__init__(name, age, health, price)
        self.race = race
        self.energy = energy
        
    def show_characteristics(self):
        return f"Raza: {self.race}, nivel de energia: {self.energy}"
    
    
    
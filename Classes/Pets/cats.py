from Classes.Pets.pets import Pets

class Cats(Pets):
    def __init__(self, name, age, health, price,race,independence,):
        super().__init__(name, age, health, price)
        self.race = race
        self.independence = independence
        
    def show_characteristics(self):
        return f"Raza: {self.race}, Independencia: {self.independence}"
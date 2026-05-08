class Client:
    def __init__(self,name,addres,cell):
        self.name = name
        self.addres = addres
        self.cell = cell
        self.purchase_history = []
        
    def update_info(self,addres=None,cell=None):
        if addres:
            self.addres = addres
        if cell:
            self.cell = cell
            
    def  register_purchase(self,purchase):
        self.purchase_history.append(purchase)
    
    def show_information(self):
        return f"El cliente {self.name} , Direccion: {self.addres}, Telefono: {self.cell} "
    
    
    
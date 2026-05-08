from Classes.Pets.cats import Cats
from Classes.Pets.dogs import Doggs
from Classes.customer import Client
from Classes.product import Product
from Classes.sale import Sale
from Classes.stock import Stock


# Features for the console interface

def pets_registration():
    typee = input("Ingrese el tipo de mascota (Gato/Perro): ").strip().lower()
    name = input("Nombre de la mascota: ")
    age = int(input("Edad de la mascota: "))
    health = input("Estado de salud de la mascota: ")
    price = float(input("Precio de la mascota: "))
    
    if typee == "perro":
        raza = input("Raza del Perro: ")
        energy = input("Nivel de energia del Perro: ")
        pet = Doggs(name,age,health,price,raza,energy)
    elif typee == "gato":
         
        raza = input("Raza del Gato: ")
        independeci = input("Nivel de Independencia del Gato: ")
        pet = Cats(name,age,health,price,raza,independeci)
        
    return pet

def client_registration():
    name = input("Nombre del cliente: ")
    addres = input("Ingrese su direccion: ")
    cell = input("Telefono del cliente: ")
    client = Client(name,addres,cell)
    return client


def product_registration():
    name = input("Ingrese nombre del producto: ")
    category = input("Ingrese la categoria del producto: ")
    price = float(input("Ingrese el precio del producto: "))
    amout = input("Ingrese la cantidad del producto: ")
    product = Product(name,category,price,amout)
    return product

def sale_registration(clients,stock):
    client_name = input("Nombre del cliente: ")
    client = next((c for c in clients if c.name == client_name), None)
    if not client:
        print("Cliente no encontrado")
        return
    
    products = []
    
    while True:
        product_name = input("Nombre del producto (deje vacio para finalizar): ")
        if not product_name:
            break
        
        product = next((p for p in stock if p.name == product_name), None)
        
        if product:
            products.append(product)
        else:
            print("Producto no encontrado..")
            
    if products:
        sale = Sale(client,products)
        sale.register_sale()
        print("La venta ha sido registrada con exito")
    else:
        print("No se han registrado productos para la venta !")
        

    
def show_menu():
    print("\n <---------- menu de gestion Patas Felices --------->")
    print("Opcion 1 : Registar Mascota: ")
    print("Opcion 2:  Registar Cliente: ")
    print("Opcion 3 : Registar Producto: ")
    print("Opcion 4 : Registar Venta: ")
    print("Opcion 5 : Mostar informacion acerca de Mascotas: ")
    print("Opcion 5 : Mostar informacion acerca de Clientes: ")
    print("Opcion 5 : Mostar informacion acerca de Productos: ")
    print("Opcion 8 : Generar alerta Inventario: ")
    print("Opcion 9 : Registar Mascota: ")
    
    
    
    
def main():
    
        pets = []
        clients = []
        stock = []
        stock_check = Stock()
        while True:
            show_menu()
            option = input("Seleccione una opcion: ")
            
            if option == "1":
                pet = pets_registration()
                if pet:
                    pets.append(pet)
                    print("Mascota registrada con exito :) ")
            elif option == "2":
                client = client_registration()
                if client:
                    clients.append(client)
                    print("El Cliente se registro con exito :) ")
            elif option == "3":
                produc = product_registration()
                if produc:
                    stock.append(produc)
                    stock_check.add_product(produc)
                    print("El Producto se registro con exito :) ")
            elif option == "4":
                sale_registration(clients,stock)
            elif option == "5":
                for pet in pets:
                    print(pet.show_information())
                    if isinstance(pet, Doggs) or isinstance(pet, Cats):
                        print(f"\n{pet.show_characteristics()}")
            elif option == "6":
                for client in clients:
                    print(client.show_information())
            elif option == "7":
                for produc in stock:
                    print(produc.show_information())
            elif option == "8":
                minimun_um = int(input("Ingrese el umbral minimo del inventario: "))
                print(stock_check.alert(minimun_um))
            elif option == "9":
                print("Saliendo del sistema, gracias por usar Patitas Felices :)")
                break
            else:
                print("La opcion marcada no es valida !!")
                
                
    
if __name__ == "__main__":
    main()
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
        
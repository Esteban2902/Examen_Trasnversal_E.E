
def stock_marca(marca):
    for marca in productos.items():
        if marca == productos[0]:
            print("El stock es: ", {stock[0]})


def busqueda_precio(p_min, p_max):

    if p_min and p_max:
           lista_precios = []
           lista_precios.append(f"{[productos][0]}{productos}")


def actualizar_precio(modelo, p):
    for p in stock.items():
     stock["modelo"[0]] = p
     
     if modelo not in productos:
        print("El modelo no se encuentra en los productos")
        return False
     else:
        return True
        

productos = {
    '8475HD': ['HP', 15.6, '8GB', 'DD', '1T', 'Intel Core i5', 'Nvidia GTX1050'],
    '2175HD': ['lenovo', 14, '4GB', 'SSD', '512GB', 'Intel Core i5', 'Nvidia GTX1050'],
    'JjfFHD': ['Asus', 14, '16GB', 'SSD', '256GB', 'Intel Core i7', 'Nvidia RTX2080Ti'],
    'fgdxFHD': ['HP', 15.6, '8GB', 'DD', '1T', 'Intel Core i3', 'integrada'],
    'GF75HD': ['Asus', 15.6, '8GB', 'DD', '1T', 'Intel Core i7', 'Nvidia GTX1050'],
    '123FHD': ['lenovo', 14, '6GB', 'DD', '1T', 'AMD Ryzen 5', 'integrada'],
    '342FHD': ['lenovo', 15.6, '8GB', 'DD', '1T', 'AMD Ryzen 7', 'Nvidia GTX1050'],
    'UWU131HD': ['Dell', 15.6, '8GB', 'DD', '1T', 'AMD Ryzen 3', 'Nvidia GTX1050'], 
}


stock = {
    '8475HD': [387990,10], '2175HD': [327990,4], 'JjfFHD': [424990,1],
    'fgdxFHD': [664990,21], '123FHD': [290890,32], '342FHD': [444990,7],
    'GF75HD': [749990,2], 'UWU131HD': [349990,1], 'FS1230HD': [249990,0], 
}


while True:
        
    print("*** MENÚ PRINCIPAL ***")
    print("1. Stock marca.")
    print("2. Búsqueda por precio.")
    print("3. Actualizar precio.")
    print("4. Salir")

    while True:

            try:
                op = int(input("Ingrese una opción: "))
                if op <= 0 or op > 4:
                    print("Ingrese una opción válida!(1-4)")
                else:
                    break
            except ValueError:
                print("Ingrese una opción valida!(1-4)") 

    if op == 1:

        marca = input("Ingrese la marca a consultar: ")

        stock_marca(marca)

    elif op == 2:

        while True:

            try:

               p_min = int(input("Ingrese el precio mínimo: "))
               p_max = int(input("Ingrese le precio máximo: "))

               if busqueda_precio(p_min, p_max):
                break
               else:
                   print("No hay notebooks en ese rango de precios")
               
            except ValueError:
                print("Debe ingresar valores válidos")
     

    elif op == 3:

        nuevo_intento = "si"

        while nuevo_intento == "si":

            modelo = input("Ingrese el modelo que desea actualzar: ")
            p = int(input("Ingrese el nuevo monto del modelo: "))
            if actualizar_precio(modelo, p):
                print("Precio actualizado!!")
            else:
                print("El modelo no existe!!")

            nuevo_intento = input("Desea actualizar otro precio de notebook(si/no) : ").upper
            if nuevo_intento == "no":
                break


    elif op == 4:
        print("Programa finalizado")
    break    





        
       

        



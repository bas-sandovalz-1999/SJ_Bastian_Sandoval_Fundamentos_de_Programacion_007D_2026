
juegos = {
    'G001': ['Eclipse Runner', 'PC', 'accion', 'T', True,'NovaStudio'],
    'G002': ['Puzzle Atlas', 'Switch', 'puzzle', 'E', False,'BrightWorks'],
    'G003': ['Sky Legends', 'PS5', 'aventura', 'T', True,'OrionGames'],
    'G004': ['Racing Pulse', 'PC', 'carreras', 'E', True,'VelocityLab'],
    'G005': ['Mystic Farm', 'Switch', 'simulacion', 'E', False,'GreenSeed'],
    'G006': ['Shadow Tactics', 'Xbox', 'estrategia', 'M', False,'IronGate']
    }

inventario = {
'G001': [9990, 7],
'G002': [19990, 0],
'G003': [42990, 3],
'G004': [14990, 5],
'G005': [17990, 9],
'G006': [39990, 2]
}

def val_string(mensaje):
    return mensaje.strip()!=""

def val_entero(numero:int, is_cero=False):
    if is_cero==False:
        return numero>0
    if is_cero==True:
        return numero>=0

def val_clasificacion(mensaje):
    if mensaje.upper()=="S":
        return mensaje.upper().strip()=="S"
    elif mensaje.upper()=="T":
        return mensaje.upper().strip()=="T"
    elif mensaje.upper()=="M":
        return mensaje.upper().strip()=="M"
    else:
        return False

def val_multiplayer(mensaje):
    if mensaje.lower()=="s":
        return mensaje.lower().strip()=="s"
    elif mensaje.lower()=="n":
        return mensaje.lower().strip()=="n"
    else:
        return False

def buscar_codigo(codigo):
    if codigo.upper() in juegos or codigo.upper() in inventario:
        return True
    else:
        return False

def stock_plataforma(plataforma):
    lista_key=[]
    cantidad = 0
    for key in juegos:
        if plataforma.upper()==juegos[key][1].upper():
            lista_key.append(key)
    for key in lista_key:
        if key in inventario:
            cantidad += inventario[key][1]
    
    if cantidad >= 0:
        print(f"El total de stock disponibles es: {cantidad}")
    
def busqueda_precio(p_min, p_max):
    encontrar=[]
    for key, dato in inventario.items():
        precio = dato[0]
        unidad = dato[1]
        if p_min <= precio <= p_max and unidad>0:
            if key in juegos:
                titulo = juegos[key][0]
                encontrar.append(f"{titulo}--{key}")
    encontrar.sort()
    if len(encontrar)==0:
        print("No hay juegos en ese rango de precios.")
    else:
        print(encontrar)


def actualizar_precio(codigo, precio_nuevo):
    respuesta = ""
    while respuesta!="n":
        if not buscar_codigo(codigo):
            print("El código no existe")
        else:
            inventario[codigo][0]=precio_nuevo
            print("Precio actualizado")
        respuesta = input("¿Desea actualizar otro precio (s/n)?").lower().strip()
        if respuesta !="s" and respuesta != "n":
            print("Debe ingresar s/n")

def agregar_juego(codigo, titulo, plataforma, genero, clasificacion, multiplayer, editor, precio, stock):
    lista_juegos = [titulo, plataforma, genero, clasificacion, multiplayer, editor]
    lista_inventario = [precio, stock]
    if buscar_codigo(codigo) == True:
        return False
    else:
        juegos.update({codigo:lista_juegos})
        inventario.update({codigo:lista_inventario})
        return True

def eliminar_juego(codigo):
    if not buscar_codigo(codigo):
        return False
    else:
        del juegos[codigo]
        del inventario[codigo]
        return True

def opciones():
    op = input("Ingrese opción: ")
    return op

def menu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Stock por plataforma")
    print("2. Búsqueda de juegos por rango de precio")
    print("3. Actualizar precio de juego")
    print("4. Agregar juego")
    print("5. Eliminar juego")
    print("6. Salir")
    print("=====================================")

def opcion_stock():
    plataforma = input("Ingrese plataforma a consultar: ").upper().strip()
    stock_plataforma(plataforma)
    return

def opcion_busqueda():
    while True:
        try:
            p_min = int(input("Ingrese precio mínimo: "))
            p_max = int(input("Ingrese precio maximo: "))
            if p_min > p_max:
                print("Precio minimo debe ser menor que el precio maximo")
                continue
            if p_min<0 or p_max<0:
                print("Estos valores deben ser mayores o iguales a cero y el p_min menor o igual al p_max")
                continue
            break

        except ValueError:
            print("Debe ingresar valores enteros")
    busqueda_precio(p_min, p_max)

def opcion_actualizar():
    while True:
        codigo = input("Ingrese el codigo a actualizar: ").upper().strip()
        if not buscar_codigo(codigo):
            print("Codigo no encontrado")
        else:
            print("Codigo encontrado")
            try:
                nuevo_precio = int(input("Ingrese el nuevo precio"))
                if nuevo_precio <= 0:
                    nuevo_precio = int(input("Ingrese otra vez el nuevo precio"))
                else:
                    actualizar_precio(codigo, nuevo_precio)
                    break
            except ValueError:
                print("Ingrese un formato valido de precio")

def opcion_agregar():
    codigo = input("Ingrese código del juego: ")
    if not val_string(codigo):
        print("Codigo no debe estar vacio")
        return
    if buscar_codigo(codigo):
        print("Codigo ya esta en el registro, volviendo al menu")
        return

    titulo = input("Ingrese título: ")
    if not val_string(titulo):
        print("Titulo no debe estar vacio")
        return

    plataforma = input("Ingrese plataforma: ")
    if not val_string(plataforma):
        print("Plataforma no debe estar vacio")
        return

    genero = input("Ingrese genero: ")
    if not val_string(genero):
        print("Genero no debe estar vacio")
        return

    clasificacion = input("Ingrese clasificación: ")
    if not val_clasificacion(clasificacion):
        print("Clasificacion no debe estar vacio")
        return

    multiplayer = input("¿Es multiplayer? (s/n): ")
    if not val_multiplayer(multiplayer):
        print("Multiplayer no valido")
        return
    
    if multiplayer.lower().strip()=="s":
        multiplayer=True
    if multiplayer.lower().strip()=="n":
        multiplayer=False

    editor = input("Ingrese editor: ")
    if not val_string(editor):
        print("Clasificacion no debe estar vacio")
        return
    
    try:
        precio = int(input("Ingrese precio: "))
        if not val_entero(precio):
            print("Precio debe ser mayor a cero")
            return

        stock = int(input("Ingrese stock: "))
        if not val_entero(stock, True):
            print("Stock debe ser mayor o igual a cero")
            return
    except ValueError:
        print("Debe ingresar valores enteros")
        return

    if not agregar_juego(codigo, titulo, plataforma, genero, clasificacion, multiplayer, editor, precio, stock):
        print("El código ya existe")
    else:
        agregar_juego(codigo, titulo, plataforma, genero, clasificacion, multiplayer, editor, precio, stock)
        print("Juego agregado")

def opcion_eliminar():
    codigo = input("Ingrese el codigo a eliminar").upper().strip()
    if not buscar_codigo(codigo):
        print("El código no existe")
        return
    if buscar_codigo(codigo):
        eliminar_juego(codigo)
        print("Juego eliminado")
        return

def main():
    while True:
        menu()
        opc = opciones()

        if opc=="1":
            opcion_stock()
        
        elif opc=="2":
            opcion_busqueda()

        elif opc=="3":
            opcion_actualizar()

        elif opc=="4":
            opcion_agregar()

        elif opc=="5":
            opcion_eliminar()

        elif opc=="6":
            print("Programa finalizado")
            break
        else:
            print("Ingrese una opcion valida")

main()

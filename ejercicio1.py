def mostrarMenu():
    print("\n======== MENÚ PRINCIPAL ========")
    print("1. Unidades por categoría")
    print("2. Búsqueda de herramientas por rango de precio")
    print("3. Actualizar precio de herramienta")
    print("4. Agregar herramienta")
    print("5. Eliminar herramienta")
    print("6. Salir")
    print("=================================")


def leerOpcion():
    opcion = 0
    valido = False
    while not valido:
        opcionInput = input("Seleccione una opción (1-6): ").strip()
        if opcionInput.isdigit():
            opcion = int(opcionInput)
            if 1 <= opcion <= 6:
                valido = True
            else:
                print("Debe seleccionar una opción válida.")
        else:
            print("Debe seleccionar una opción válida.")
    return opcion
def buscarCodigo(diccionario, codigo):
    codigoUpper = codigo.strip().upper()
    return codigoUpper in diccionario

def unidadesCategoria(herramientas, bodega, categoria):
    categoriaBuscada = categoria.strip().lower()
    totalUnidades = 0
    encontrado = False
    for codigo, datos in herramientas.items():
        catHerramienta = datos[1].lower()
        if catHerramienta == categoriaBuscada:
            encontrado = True
            if codigo in bodega:
                unidades = bodega[codigo][1]
                totalUnidades += unidades
    if encontrado:
        print(f"\nTotal de unidades disponibles para la categoría '{categoria}': {totalUnidades}")
    else:
        print(f"\nNo se encontraron herramientas en la categoría '{categoria}'.")

def buscarHerramientas(herramientas, bodega, precioMin, precioMax):
    resultados = []
    for codigo, datosBodega in bodega.items():
        precio = datosBodega[0]
        unidades = datosBodega[1]
        if precioMin <= precio <= precioMax and unidades > 0:
            if codigo in herramientas:
                nombre = herramientas[codigo][0]
                resultados.append(f"{nombre}--{codigo}")
    resultados.sort()
    return resultados


def actualizarPrecio(bodega, codigo, nuevoPrecio):
    if buscarCodigo(bodega, codigo):
        codigoUpper = codigo.strip().upper()
        bodega[codigoUpper][0] = nuevoPrecio
        return True
    return False

def validarTexto(texto):
    return len(texto.strip()) > 0

def validarEsElectrica(resp):
    return resp.strip().lower() in ['s', 'n']

def validarPrecio(precio):
    return precio > 0

def validarUnidades(unidades):
    return unidades >=0

def agregarHerramienta(herramientas, bodega, codigo, nombre, categoria, subcategoria, marca, paisOrigen, esElectrica, precio, unidades):
    codigoUpper = codigo.strip().upper()
    if buscarCodigo(herramientas, codigoUpper) or buscarCodigo(bodega, codigoUpper):
        return False
    herramientas[codigoUpper] = [nombre.strip(), categoria.strip().lower(), subcategoria.strip().lower(), marca.strip(), paisOrigen.strip(), esElectrica]
    bodega[codigoUpper] = [precio, unidades]
    return True

def eliminarHerramienta(herramientas, bodega, codigo):
    codigoUpper = codigo.strip().upper()
    if buscarCodigo(herramientas, codigoUpper) or buscarCodigo(bodega, codigoUpper):
        if codigoUpper in herramientas:
            herramientas.pop(codigoUpper)
        if codigoUpper in bodega:
            bodega.pop(codigoUpper)
        return True
    return False

def sistemaTecnoTools():
    herramientas = {
        'H001': ['Taladro Percutor', 'electrica', 'taladro', 'Bosch','Alemania', True],
        'H002': ['Martillo Carpintero', 'manual', 'martillo', 'Stanley','USA', False],
        'H003': ['Sierra Circular', 'electrica', 'sierra', 'DeWalt','USA', True],
        'H004': ['Nivel Laser', 'medicion', 'nivel', 'Leica', 'Suiza',True],
        'H005': ['Juego Llaves', 'manual', 'llave', 'Tramontina','Brasil', False],
        'H006': ['Lijadora Orbital', 'electrica', 'lijadora', 'Makita','Japon', True],
}

    bodega = {
        'H001': [89990, 8],
        'H002': [12990, 15],
        'H003': [149990, 3],
        'H004': [199990, 0],
        'H005': [34990, 6],
        'H006': [79990, 4],
}

    opcion = 0
    while opcion !=6 :
        mostrarMenu()
        opcion = leerOpcion()

        if opcion == 1:
            categoria = input("Ingrese la categoría a buscar: ")
            unidadesCategoria(herramientas, bodega, categoria)

        elif opcion == 2:
            valido = False
            precioMin = 0
            precioMax = 0
            while not valido:
                try:
                    minInput = input("Ingrese precio mínimo: ").strip()
                    precioMin = int(minInput)
                    maxInput = input("Ingrese precio máximo: ").strip()
                    precioMax = int(maxInput)
                    if precioMin >= 0 and precioMax >= 0 and precioMin <= precioMax:
                        valido = True
                    else:
                        print("El precio mínimo debe ser mayor o igual a cero y menor o igual al precio máximo")
                except ValueError:
                    print("Debe ingresar valores enteros")

            listaEncontrados = buscarHerramientas(herramientas, bodega, precioMin, precioMax)
            if len(listaEncontrados) >0:
                print(f"Las herramienras encontradas son: {listaEncontrados}")
            else:
                print("No hay herramientas en ese rango de precios.")

        elif opcion == 3:
            continuar = 's'
            while continuar == 's':
                codigo = input("Ingrese código de la herramienta: ").strip()
                validoPrecio = False
                nuevoPrecio = 0
                while not validoPrecio:
                    try:
                        precioInput = input("Ingrese nuevo precio: ").strip()
                        nuevoPrecio = int(precioInput)
                        if nuevoPrecio >0:
                            validoPrecio = True
                        else:
                            print("El precio debe ser un número entero mayor a cero")
                    except ValueError:
                        print("Debe ingresar valores enteros")
                exito = actualizarPrecio(bodega, codigo, nuevoPrecio)
                if exito:
                    print("Precio actualizado")
                else:
                    print("El codigo no existe")
                resp = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()
                continuar = resp if resp in ['s', 'n'] else 'n'

        elif opcion == 4:
            codigo = input("Ingrese codigo de la herramienta: ").strip()
            if not validarTexto(codigo):
                print("El codigo no puede estar vacío")
            else:
                nombre = input("Ingrese el nombre: ").strip()
                categoria = input("Ingrese categoría: ").strip()
                subcategoria = input("Ingrese subcategoría: ").strip()
                marca = input("Ingrese marca: ").strip()
                paisOrigen = input("Ingrese país de orígen: ").strip()
                respElec = input("¿Es electrica? (s/n): ").strip()

                if not (validarTexto(nombre) and validarTexto(categoria) and validarTexto(subcategoria) and validarTexto(marca) and validarTexto(paisOrigen) and validarEsElectrica(respElec)):
                    print("Error en las validaciones")
                else:
                    esElectrica = (respElec.lower() == 's')
                    try:
                        precioInput = input("Ingrese precio: ").strip()
                        precio = int(precioInput)
                        unidadesInput = input("Ingrese unidades: ").strip()
                        unidades = int(unidadesInput)
                        if not (validarPrecio(precio) and validarUnidades(unidades)):
                            print("El precio debe ser mayor a 0 y las unidades mayores o iguales a 0.")
                        else:
                            resultado = agregarHerramienta(herramientas, bodega, codigo, nombre, categoria, subcategoria, marca, paisOrigen, esElectrica, precio, unidades)
                            if resultado:
                                print("Herramienta agregada")
                            else:
                                print("El codigo ya existe")
                    except ValueError:
                        print("Debe ingresar valores enteros para precio y unidades")

        elif opcion == 5:
            codigo = input("Ingrese codigo de la herramienta a eliminar: ").strip()
            resultado = eliminarHerramienta(herramientas, bodega, codigo)
            if resultado:
                print("Herramienta eliminada")
            else:
                print("El codigo no existe")

        elif opcion == 6:
            print("Programa finalizado.")                    
                



if __name__ == "__main__":
    sistemaTecnoTools()
    